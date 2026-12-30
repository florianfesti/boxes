import pytest

try:
    from boxes.Color import Color
    from boxes.generators.flexbook import FlexBook
except ImportError:
    import sys
    from pathlib import Path
    sys.path.append(Path(__file__).resolve().parent.parent.__str__())
    from boxes.Color import Color
    from boxes.generators.flexbook import FlexBook


@pytest.mark.parametrize("edge_width", [0.5, 1.5])
def test_cover_fits_walls_and_latch(edge_width: float) -> None:
    """Changing the overhang must leave the book's interior dimensions intact."""
    book = FlexBook()
    book.parseArgs([
        "--x=115", "--y=35", "--h=170", "--thickness=4.6",
        f"--FingerJoint_edge_width={edge_width}", "--reference=0", "--burn=0",
    ])
    height, t = book.h, book.thickness
    book.open()
    book.render()

    cover = book.surface.parts[0]
    bounds = cover.extents()
    holes = [p.extents() for p in cover.pathes if p.params["rgb"] == Color.INNER_CUT]
    xs = [(hole.xmin + hole.xmax) / 2 for hole in holes]
    ys = [(hole.ymin + hole.ymax) / 2 for hole in holes]

    # The two side walls enclose the requested height between their inner faces.
    assert max(ys) - min(ys) == pytest.approx(height + t)
    assert min(ys) - bounds.ymin == pytest.approx((edge_width + 0.5) * t)
    # The latch should fold onto the opposite wall's fingers.
    assert bounds.xmax - max(xs) == pytest.approx(min(xs) - bounds.xmin)
    # Both bracket holes stay two thicknesses behind the latch slot.
    assert sorted(xs)[-3:-1] == pytest.approx([max(xs) - 2*t] * 2)
