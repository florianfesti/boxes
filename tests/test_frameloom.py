import math

import pytest

from boxes.Color import Color
from boxes.generators.frameloom import FrameLoom


@pytest.mark.parametrize("thickness", [3.0, 5.0, 8.0, 12.0])
def test_frameloom_scales_with_wood_thickness(thickness: float) -> None:
    """Thicker wood keeps slot margins, foot hole clearances, and axle geometry intact."""
    loom = FrameLoom()
    loom.parseArgs([
        "--warpthreads=38",
        "--warpspacing=3.5",
        f"--thickness={thickness}",
        "--include2by2heddle=true",
        "--includediamondheddle=true",
        "--reference=0",
        "--burn=0",
    ])
    loom.open()
    loom.render()

    frame = loom.surface.parts[0]
    foot = loom.surface.parts[1]
    heddle = loom.surface.parts[4]

    frame_bounds = frame.extents()
    inner_cuts = [
        p.extents() for p in frame.pathes if p.params.get("rgb") == Color.INNER_CUT
    ]
    assert len(inner_cuts) == 2
    left_slot, right_slot = sorted(inner_cuts, key=lambda e: e.xmin)
    assert left_slot.xmax - left_slot.xmin == pytest.approx(thickness)
    assert right_slot.xmax - right_slot.xmin == pytest.approx(thickness)
    # Foot slots stay clear of both the outer frame edge and the inner working cutout.
    assert left_slot.xmin - frame_bounds.xmin == pytest.approx(5.5, abs=0.05)
    assert frame_bounds.xmax - right_slot.xmax == pytest.approx(5.5, abs=0.05)
    assert right_slot.xmin - left_slot.xmax == pytest.approx(
        38 * 3.5 + 2 * 6.5, abs=0.05
    )

    foot_bounds = foot.extents()
    foot_holes = [
        p.extents() for p in foot.pathes if p.params.get("rgb") == Color.INNER_CUT
    ]
    assert len(foot_holes) == 1
    hole = foot_holes[0]
    hole_radius = (hole.xmax - hole.xmin) / 2
    expected_handle_width = math.sqrt(4 * 4.25**2 - 3.0**2) + (thickness - 3.0)
    expected_radius = math.hypot(expected_handle_width, thickness) / 2
    assert hole_radius == pytest.approx(expected_radius, rel=0.02)
    expected_neck = 23 + max(0.0, expected_radius - 4.25)
    assert left_slot.ymax - left_slot.ymin == pytest.approx(expected_neck, abs=0.05)
    # Foot grows with the wider hole so wall clearance (~4.05 mm left, ~1.95 mm
    # above the frame surface) never collapses on thicker wood.
    assert foot_bounds.ymax - foot_bounds.ymin == pytest.approx(
        40 + 2 * max(0.0, expected_radius - 4.25) + thickness + 3, abs=0.05
    )
    assert hole.xmin - foot_bounds.xmin == pytest.approx(4.05, abs=0.25)
    assert 1.9 <= hole.ymin - (foot_bounds.ymin + 3 + thickness) <= 2.6

    # Heddle axle never shrinks below material thickness and fits inside the foot hole.
    heddle_bounds = heddle.extents()
    assert heddle_bounds.xmax - heddle_bounds.xmin > 2 * 18 + thickness
