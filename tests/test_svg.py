from __future__ import annotations

import hashlib
import math
import sys
from pathlib import Path

import pytest
from lxml import etree

try:
    import boxes
except ImportError:
    sys.path.append(Path(__file__).resolve().parent.parent.__str__())
    import boxes

import boxes.generators


import yaml


class TestSVG:
    """Test SVG creation of box generators.
    Just test generators which have a default output without an input requirement.
    Uses files from examples folder as reference.
    """

    configPath = Path(__file__).parent.parent / 'examples.yml'
    with configPath.open() as ff:
        configData = yaml.safe_load(ff)

    all_generators = boxes.generators.getAllBoxGenerators()
    generators_by_name = {b.__name__: b for b in all_generators.values()}

    notTestGenerators = set()
    brokenGenerators = set()
    additionalTests = []
    # find the __ALL__ generator in examples.yml
    for ii, box_settings in enumerate(configData.get("Boxes")):
        if box_settings.get("box_type") == "__ALL__":
            notTestGenerators = set(box_settings.get("skipGenerators", []))
            brokenGenerators = set(box_settings.get("brokenGenerators", []))
        else:
            additionalTests.append(box_settings)
    avoidGenerator = notTestGenerators | brokenGenerators

    def test_generators_available(self) -> None:
        assert len(self.all_generators) != 0

    @pytest.mark.parametrize("style", ["CW Swirl", "CCW Swirl"])
    @pytest.mark.parametrize("arms, burn", [(7, 0.04), (3, 0)])
    def test_fan_swirl_closure(self, style: str, arms: int, burn: float) -> None:
        fan = self.generators_by_name["FanHole"]()
        fan.parseArgs([
            f"--style={style}", f"--arms={arms}", "--diameter=75",
            "--inner_disc=0.43", f"--burn={burn}", "--reference=0",
        ])
        fan.open()
        fan.render()
        svg = etree.fromstring(fan.close().getvalue())

        # The SVG writer emits Z only when a cut ends where it started.
        cuts = " ".join(p.attrib["d"] for p in svg.findall(".//{*}path"))
        assert cuts.count("M") == arms + 4  # swirls and mounting holes
        assert cuts.count("Z") == arms + 4

    @pytest.mark.parametrize("stretch", [0.95, 1.05])
    def test_heartbox_stretch(self, stretch: float) -> None:
        def render(factor):
            box = self.generators_by_name["HeartBox"]()
            box.parseArgs(["--x=150", "--thickness=3", "--reference=0",
                           f"--Flex_stretch={factor}"])
            box.open()
            box.render()
            svg = etree.fromstring(box.close().getvalue())
            cuts = [p.attrib["d"] for p in svg.findall(".//{*}path")]
            assert sum(d.count("Z") for d in cuts) == 4  # two walls and two faces
            return float(svg.attrib["width"].removesuffix("mm")), cuts[-2:]

        width, faces = render(1.0)
        adjusted, adjusted_faces = render(stretch)
        # Two semicircles of radius 150/3 - 3/2, laid out side by side.
        delta = 2 * math.pi * 48.5 * (1 / stretch - 1)
        assert adjusted - width == pytest.approx(delta, abs=0.01)
        assert adjusted_faces == faces

    @pytest.mark.parametrize("stretch", ["0", "-1", "nan", "inf"])
    def test_heartbox_invalid_stretch(self, stretch: str) -> None:
        box = self.generators_by_name["HeartBox"]()
        box.parseArgs([f"--Flex_stretch={stretch}"])
        box.open()
        with pytest.raises(ValueError, match="stretch"):
            box.render()

    # svgcheck currently do not allow inkscape custom tags.
    # @staticmethod
    # def is_valid_svg(file_path: str) -> bool:
    #     result = subprocess.run(['svgcheck', file_path], capture_output=True, text=True)
    #     return "INFO: File conforms to SVG requirements." in result.stdout

    @staticmethod
    def get_additional_test_args_hash(generator_settings):
        # this needs to stay synchronized with boxes_main example_output_fname_formatter
        boxArgs = []
        for kk, vv in generator_settings["args"].items():
            boxArgs.append(f"--{kk}={vv}")
        argsHash = hashlib.sha256(" ".join(sorted(boxArgs)).encode("utf-8")).hexdigest()
        return boxArgs, argsHash

    @staticmethod
    def is_valid_xml_by_lxml(xml_string: str) -> bool:
        try:
            etree.fromstring(xml_string)
            return True
        except etree.XMLSyntaxError:
            return False

    @staticmethod
    def idfunc(val) -> str:
        return f"{val.__name__}"

    @staticmethod
    def idfunc_args(generator_idx) -> str:
        generator_settings = TestSVG.additionalTests[generator_idx]
        boxName = generator_settings["box_type"]
        boxArgs, argsHash = TestSVG.get_additional_test_args_hash(generator_settings)
        boxArgs = " ". join(boxArgs)
        return f"{boxName}_{generator_idx}_{argsHash}_{boxArgs}"

    @pytest.mark.parametrize(
        "generator",
        all_generators.values(),
        ids=idfunc.__func__,
    )
    def test_default_generator(self, generator: type[boxes.Boxes], capsys) -> None:
        boxName = generator.__name__
        if boxName in self.avoidGenerator:
            pytest.skip("Skipped generator")
        box = generator()
        box.parseArgs("")
        box.metadata["reproducible"] = True
        box.open()
        box.render()
        boxData = box.close()

        out, err = capsys.readouterr()

        assert 100 < boxData.__sizeof__(), "No data generated."
        assert 0 == len(out), "Console output generated."
        assert 0 == len(err), "Console error generated."

        # Use external library lxml as cross-check.
        assert self.is_valid_xml_by_lxml(boxData.getvalue()) is True, "Invalid XML according to library lxml."

        file = Path(__file__).resolve().parent / 'data' / (boxName + '.svg')
        file.write_bytes(boxData.getvalue())

        # Use example data from repository as reference data.
        referenceData = Path(__file__).resolve().parent.parent / 'examples' / (boxName + '.svg')
        assert referenceData.exists() is True, "Reference file for comparison does not exist."
        assert referenceData.is_file() is True, "Reference file for comparison does not exist."
        assert referenceData.read_bytes() == boxData.getvalue(), "SVG files are not equal. If change is intended, please update example files."

    if additionalTests:
        @pytest.mark.parametrize(
            "generator_idx",
            range(len(additionalTests)),
            ids=idfunc_args.__func__,
        )
        def test_additional_generator(self, generator_idx, capsys) -> None:
            generator_settings = self.additionalTests[generator_idx]
            boxType = generator_settings.get("box_type", None)
            if boxType is None:
                pytest.fail("box_type must be provided for additional tests")
            generator = self.generators_by_name.get(boxType, None)
            if generator is None:
                pytest.fail(f"{boxType} is not a valid generator {self.all_generators.keys()}")
            boxName = generator_settings.get("name", boxType)
            box = generator()

            boxArgs, argsHash = TestSVG.get_additional_test_args_hash(generator_settings)

            box.parseArgs(boxArgs)
            box.metadata["reproducible"] = True
            box.metadata["args_hash"] = argsHash
            box.open()
            box.render()
            boxData = box.close()

            out, err = capsys.readouterr()

            assert 100 < boxData.__sizeof__(), "No data generated."
            assert 0 == len(out), "Console output generated."
            assert 0 == len(err), "Console error generated."

            # Use external library lxml as cross-check.
            assert self.is_valid_xml_by_lxml(boxData.getvalue()) is True, "Invalid XML according to library lxml."

            file = Path(__file__).resolve().parent / 'data' / (boxName + '_' + argsHash[0:8] + '.svg')
            file.write_bytes(boxData.getvalue())

            # Use example data from repository as reference data.
            referenceData = Path(__file__).resolve().parent.parent / 'examples' / (boxName + '_' + argsHash[0:8] + '.svg')
            assert referenceData.exists() is True, "Reference file for comparison does not exist."
            assert referenceData.is_file() is True, "Reference file for comparison does not exist."
            assert referenceData.read_bytes() == boxData.getvalue(), "SVG files are not equal. If change is intended, please update example files."

    def test_abandoned_examples(self, capsys) -> None:
        # Load the args hash for all defined additionalTests
        validTests: set[tuple[str, str]]  = set()
        for generator_settings in self.additionalTests:
            boxType = generator_settings.get("box_type", None)
            boxName = generator_settings.get("name", boxType)

            if boxName is None:
                continue
            generator = self.generators_by_name.get(boxType, None)
            if generator is None:
                continue

            boxArgs, argsHash = TestSVG.get_additional_test_args_hash(generator_settings)
            validTests.add((boxName, argsHash[0:8]))

        # Now look for the files
        exampleFiles: set[tuple[str, str]] = set()
        referenceData = Path(__file__).resolve().parent.parent / 'examples'
        for referenceFile in Path(referenceData).iterdir().__str__():
            if referenceFile.endswith(".svg") and "_" in referenceFile:
                boxName, argsHash = referenceFile[:-4].rsplit("_", 1)
                exampleFiles.add((boxName, argsHash))

        extraExamples = exampleFiles - validTests
        if extraExamples:
            pytest.fail(f"{len(extraExamples)} extra files found: {extraExamples}")
