from __future__ import annotations

import re
import sys
from pathlib import Path

import pytest

try:
    from boxes.generators.desksign import Desksign
except ImportError:
    sys.path.append(Path(__file__).resolve().parent.parent.__str__())
    from boxes.generators.desksign import Desksign


@pytest.mark.parametrize("label, printed", [
    ("Jörg Müller", "Jörg Müller"),
    ("10 € – “œuvre”", "10 € – “œuvre”"),
    ("(a) C:\\boxes\\", "(a) C:\\boxes\\"),
    ("Łódź", "?ód?"),  # not in the encoding of the fonts
])
def test_label_text(label: str, printed: str) -> None:
    box = Desksign()
    box.parseArgs([f"--label={label}", "--format=ps", "--reference=0"])
    box.open()
    box.render()
    ps = box.close().getvalue()

    # Read the string like a PostScript interpreter does.
    string = re.search(rb"^\(((?:[^\\()]|\\.)*)\) show$", ps, re.MULTILINE)
    assert string
    content = re.sub(rb"\\([0-7]{3}|.)", lambda m: bytes([int(m[1], 8)]) if m[1].isdigit() else m[1], string[1])
    assert content.decode("cp1252") == printed
