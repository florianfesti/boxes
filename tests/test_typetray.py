import xml.etree.ElementTree as ET

import pytest
from svgpathtools import Line, parse_path

from boxes.generators.typetray import TypeTray


def tray(**options):
    args = dict(sx=96, sy=68, outside=0, bottom_edge="F", h=55,
                labels=0, reference=0, organizer_height=18)
    args.update(options)
    box = TypeTray()
    box.parseArgs([f"--{key}={value}" for key, value in args.items()])
    box.open()
    return box


def parts(**options):
    box = tray(**options)
    box.render()
    svg = ET.fromstring(box.close().getvalue())
    result = []
    for group in svg.findall("{*}g"):
        paths = [path for element in group.findall(".//{*}path")
                 for path in parse_path(element.get("d")).continuous_subpaths()]
        assert all(path.isclosed() for path in paths)
        result.append(sorted(paths, key=lambda p: p.length(), reverse=True))
    return result


def test_disabled_divided_tray():
    settings = dict(sx="30:50", sy="40:40", bottom_edge="h", organizer_height=0)
    legacy = parts(**settings)
    assert len(legacy) == 7
    assert parts(**settings, organizer_diameter=-1, organizer_x_spacing=0,
                 organizer_y_offset="nan") == legacy


def control_points(path, origin):
    return [point - origin for segment in path for point in segment.bpoints()]


def test_plate_and_wall_joints():
    floor, plate, front, back, left, right = parts(gripwidth=40, gripheight=12)
    assert len(floor) == 1
    assert control_points(floor[0], floor[0].start) == pytest.approx(
        control_points(plate[0], plate[0].start), abs=.001)
    l, r, u, v = plate[0].bbox()
    # Compare the tips of the four sets of tabs with actual wall slot centers.
    for wall, edge, horizontal, count in (
            (front, v, True, 8), (back, u, True, 8),
            (left, l, False, 5), (right, r, False, 5)):
        tips = []
        for segment in plate[0]:
            if isinstance(segment, Line) and segment.length() > 1:
                mid = segment.point(0.5)
                if (mid.imag if horizontal else mid.real) == pytest.approx(edge):
                    tips.append(mid.real - l if horizontal else v - mid.imag)
        a, _, _, bottom = wall[0].bbox()
        slots = []
        for path in wall[1:]:
            x1, x2, y1, y2 = path.bbox()
            if x2 - x1 > 30:
                assert wall is front
                continue
            slots.append((x1 + x2) / 2 - a)
            # Subtract floor thickness and outside burn.
            assert bottom - 3.1 - (y1 + y2) / 2 == pytest.approx(16.5, abs=.001)
        assert len(slots) == count
        assert sorted(slots) == pytest.approx(sorted(tips), abs=.001)

    plain = parts(organizer_height=0, gripwidth=40, gripheight=12)
    assert [len(p) for p in plain] == [1, 2, 1, 1, 1]
    assert control_points(front[1], front[0].start) == pytest.approx(
        control_points(plain[1][1], plain[1][0].start), abs=.001)


@pytest.mark.parametrize("outside", [False, True])
def test_offset_grid(outside):
    _, plate, *_ = parts(outside=int(outside), thickness=4, burn=.16,
                         sx=104 if outside else 96, sy=76 if outside else 68,
                         h=59 if outside else 55, organizer_x_spacing=32,
                         organizer_y_spacing=30, organizer_diameter=24,
                         organizer_y_offset=2)
    l, r, u, v = plate[0].bbox()
    centers = []
    for path in plate[1:]:
        a, b, c, d = path.bbox()
        assert (b - a, d - c) == pytest.approx((23.68, 23.68), abs=.002)
        centers.append(complex(a + b - l - r, u + v - c - d) / 2)
    expected = [complex(x, y) for x in (-32, 0, 32) for y in (-13, 17)]
    assert len(centers) == len(expected)
    for point in expected:
        assert min(abs(point - p) for p in centers) < .002


def test_single_hole_excludes_tangent_rows():
    # Two 25 mm holes at pitch 30 would leave no edge stock.
    assert len(parts(sx=55, sy=57, organizer_y_offset=-1)[1]) == 2


@pytest.mark.parametrize("options, message", [
    (dict(organizer_height=-1), "height"),
    (dict(organizer_height="nan"), "height"),
    (dict(organizer_height="inf"), "height"),
    (dict(sx="45:45"), "undivided"),
    (dict(sy="40:40"), "undivided"),
    (dict(bottom_edge="h"), "bottom"),
    (dict(handle=1), "handle"),
    (dict(top_edge="F"), "open"),
    (dict(back_height=5), "open"),
    (dict(organizer_height=3), "floor"),
    (dict(organizer_height=55), "rim"),
    (dict(outside=1, organizer_height=52), "rim"),
    (dict(organizer_height=18, gripheight=18.5, gripwidth=35), "grip"),
    (dict(fingerholes="front"), "cutout"),
    (dict(fingerholes="back"), "cutout"),
    (dict(organizer_diameter=0), "diameter"),
    (dict(organizer_diameter="nan"), "finite"),
    (dict(organizer_x_spacing=25), "spacing"),
    (dict(organizer_y_spacing=24), "spacing"),
    (dict(organizer_x_spacing="inf"), "finite"),
    (dict(organizer_y_offset="nan"), "finite"),
    (dict(organizer_y_offset=21.5), "fit"),
    (dict(outside=1, sx=31), "fit"),
    (dict(FingerJoint_finger=0), "slots"),
])
def test_invalid_organizer(options, message):
    box = tray(**options)
    with pytest.raises(ValueError, match=message):
        box.render()
