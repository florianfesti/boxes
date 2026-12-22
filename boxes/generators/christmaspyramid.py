# Copyright (C) 2024-2026 Christian Hoffmann
#
#   This program is free software: you can redistribute it and/or modify
#   it under the terms of the GNU General Public License as published by
#   the Free Software Foundation, either version 3 of the License, or
#   (at your option) any later version.
#
#   This program is distributed in the hope that it will be useful,
#   but WITHOUT ANY WARRANTY; without even the implied warranty of
#   MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
#   GNU General Public License for more details.
#
#   You should have received a copy of the GNU General Public License
#   along with this program.  If not, see <http://www.gnu.org/licenses/>.

import math
from functools import partial

from boxes import *
from boxes.edges import FingerJointEdge


class ChristmasPyramid(Boxes):
    """Two-floor candle light Christmas Pyramid"""

    ui_group = "Misc"
    description = """
#### Description
This is a classic Christmas Pyramid, powered by tea candle lights.
It has six sides and two floors for figures (4 on the first floor, 3 on the second).
It is a rather complex piece and consists of almost 100 parts.

#### Generator-handled pieces
- All wooden parts
- A bottom base for figures

#### Additional requirements
- Glue
- Six tea lights
- A metal drive axle with diameter 3 mm and a length of about 335 mm (check the "Axle height" info text on the generated layout for the exact value), e.g. *[Welle (Achse) Stahl 3.0 x 335 mm](https://www.erzgebirgische-handarbeit.de/artikel-325.htm)*
- A metal ball bearing with diameter 12.5 mm, e.g. *[Stahllager Ø 12.5 mm](https://www.erzgebirgische-handarbeit.de/artikel-238.htm)*
- A metal guiding sleeve with inner diameter 4.0 mm (outer diameter should be ≤ 5 mm to fit the top plate hole), e.g. *[Führungshülse Stahl 4.0mm](https://www.erzgebirgische-handarbeit.de/artikel-741.htm)*
- Lots of wood; lay out all pieces for your laser and ensure you have enough material.

If you do not want to buy all of those parts, there are reports that the following *may* work (untested by me):

- A knitting needle may work as an axle.
- A blister package piece may work as a ball bearing.
- A piece of straw may work as a guiding sleeve.
- The pyramid mostly works without gluing, but it may be unstable. Especially the rotor and the candle holders should really be glued.

#### Tasks for yourself
- Find or design the figures you want: classic Christmas nativity figures, characters from your children's favorite TV shows, etc. The proper finger joints, which can easily be integrated with your figure, are included in the generator.
- Add any decorations, such as flowers and ornaments to the bottom floor walls, top floor walls or rotor wings.

#### Caution
While the space between the flames and any wooden parts was designed carefully for the default parameters, there is always a **risk of fire**.
**Never leave the pyramid unattended while the candles are lit.**

#### Assembly instructions
I suggest performing one assembly without any gluing for testing.
You will then have to disassemble many parts again to glue them properly.
It's worth it though.

1. Place the largest floor plate ("Floor -1") on a table.
2. Align the second largest floor plate ("Floor 0", the one with the hole for the ball bearing) on top of it.
3. Add the 6 bottom floor walls ("Floor 0-to-1 wall"). They have double-length finger joints and must reach into the lowest floor plate.
4. Place the ball bearing in the hole. You may optionally add some double-sided adhesive to keep it properly in place.
5. Add the next smaller floor plate ("Floor 1"). The bottom floor finger joints must hit the middle row of finger holes.
6. Add the six first floor windows ("Floor 1-to-2 wall"). They belong to the inner-most row of finger holes.
7. Prepare the axle: Stack the following pieces starting from the axle's spiky, bottom side: the second floor dish, the second support dish, the first floor dish, and the first support dish. Do not add the figures yet.
8. Place the axle on the ball bearing and align the first floor dish with the first floor plate. If the dish does not stay in place properly, place a small piece of sticky tape right below the support dish to prevent it from moving down.
9. Add the second floor plate ("Floor 2"; the axle stays in the pyramid). The first floor windows' finger joints have to hit the second floor plate's middle row of finger holes. This is a bit tricky to get right, so take your time.
10. Align the second floor dish with the second floor plate. Again, add a small piece of sticky tape below the support dish to prevent it from moving down, if necessary. You have to perform these steps with the axle in the pyramid. Work through the windows or from the top.
11. Add the six second floor windows ("Floor 2-to-3 wall"). They belong to the inner-most row of finger holes.
12. Attach the six top walls so their straight edges face the center.
13. Add the guiding sleeve to the top plate, put the axle through the guiding sleeve and join the top plate to the top walls.
14. Add the six larger first floor fences.
15. Add the six smaller second floor fences.
16. Assemble the rotor: Place all rotor side pieces onto the rotor middle plate. The side pieces have finger holes for the wings (diagonal) and straight finger holes for the middle plate; the middle plate has finger joints that mate with them. **Important:** Now check the orientation: On each rotor side piece, the end that joins the middle plate is the top. The orientation of the diagonal finger hole determines the rotation direction. With top-right to bottom-left, the wheel will turn clockwise. With top-left to bottom-right, the wheel will turn counter-clockwise. It's up to you to decide, especially if you have figures which move naturally into one specific direction (e.g. a horse). If in doubt, try it out. Do not add the wings yet.
17. Add the rotor top plate (the one without the hole).
18. Add the rotor bottom plate (with the hole).
19. Add the ten wings.
20. Place the rotor on the axle.
21. Add the six candle holder arms to the bottom floor walls.
22. Add the six candle holder bases to the arms.
23. Place the six candle holder rings on the bases.
24. Place the figures.
25. Try it with real candles. Cheap standard tea lights work.

**Note:** Some pieces may look like leftovers, but they aren't (e.g. candle holder rings and support dishes). Only discard them once you've fully assembled the pyramid.

If you are happy with the result, gluing is highly recommended.
For that, you will have to disassemble the pyramid again.

Highly recommended:

- Glue all rotor parts. Re-check the orientation of the diagonal finger holes before gluing. Ensure that no glue blocks the diagonal finger hole.
- Glue the candle holder arms, bases, and rings.

You can also glue all other parts.
Gluing makes it more stable, but keeping the pyramid easy to disassemble allows for space-efficient storage when it is not in use.
Not gluing the figures onto the dish may also be an advantage, as it makes them easier to replace.

#### Customizations
The pyramid has only been tested with the default parameters.
If you change any parameters, you are basically on your own.
In any case, ensure there is enough space between the candle flames and all wooden parts.

You will also need to ensure that everything still matches up.
The generator tries to derive all values from parameters or named constants, but there may still be implicit assumptions that hold for the default parameters, but not for adjusted values.

If you change any basic geometry, it may be useful to build a proof of concept from a cheap and quick-to-cut material like cardboard before starting with the real laser cutting jobs.

#### Example with ornaments and figures (not included)
Note: This pyramid's wheel turns counter-clockwise.
"""

    # This is an untested (!) feature which replaces the metal axle
    # by a lasered wooden axle. Perform sanity checks before trying to use this.
    # You will still need a piece of metal (a nail?) on the bottom and top of it:
    use_wood_axle = False

    def __init__(self) -> None:
        Boxes.__init__(self)
        self.addSettingsArgs(edges.FingerJointSettings)
        self.buildArgParser()
        # Pyramid geometry
        self.argparser.add_argument(
            "--edge_count", action="store", type=int, default=6,
            help="number of sides of the pyramid polygon (tested with 6 only)")
        self.argparser.add_argument(
            "--base_plate_edge_length", action="store", type=float, default=120.0,
            help="edge length of the base plate in mm; this determines the base size of the pyramid; all other plate sizes are derived from it")
        self.argparser.add_argument(
            "--floor_step_reduction", action="store", type=float, default=5.0,
            help="controls the progressive taper: how much smaller each floor's polygon is compared to the previous one, in mm; increase to make higher floors shrink more steeply")
        self.argparser.add_argument(
            "--floor_height_cut", action="store", type=float, default=6.0,
            help="uniform reduction: a fixed polygon height cut applied to every floor after its size is computed, in mm; increase to make all floors uniformly smaller")
        self.argparser.add_argument(
            "--floor_topmost_axle_hole_diameter", action="store", type=float, default=35.0,
            help="diameter of the axle hole in the top floor plate in mm")
        self.argparser.add_argument(
            "--side_heights", action="store", type=argparseSections, default="0:25:120:100:55",
            help="per-floor wall heights in mm, listed from the bottom floor upward; the last value positions the top axle")
        self.argparser.add_argument(
            "--floor_to_wall_space", action="store", type=float, default=12.0,
            help="vertical gap between the floor plate and the base of the walls in mm")
        self.argparser.add_argument(
            "--wall_space_per_side", action="store", type=float, default=0.8,
            help="space left on each side of the walls in mm (to avoid clashing with its neighbors)")

        # Figures and dishes
        self.argparser.add_argument(
            "--figure_floor_count", action="store", type=int, default=2,
            help="number of floors that can hold figures (tested with figure_floor_count=2 only)")
        self.argparser.add_argument(
            "--figure_finger_hole_count", action="store", type=int, default=2,
            help="number of finger holes for figures")
        self.argparser.add_argument(
            "--figure_to_dish_edge_space", action="store", type=argparseSections, default="18:18",
            help="space from figures to the dish edge per floor in mm; provide one value per figure floor")
        self.argparser.add_argument(
            "--floor_to_dish_space", action="store", type=float, default=9.0,
            help="space between each dish and its floor in mm")
        self.argparser.add_argument(
            "--floor_support_dish_diameter", action="store", type=float, default=20.0,
            help="diameter of the support dish in mm")

        # Axle and bearing
        self.argparser.add_argument(
            "--axle_diameter", action="store", type=float, default=3.0,
            help="diameter of the axle in mm")
        self.argparser.add_argument(
            "--axle_guidance_hole_diameter", action="store", type=float, default=5.0,
            help="diameter of the hole in the top plate that guides the axle in mm; must be larger than the axle diameter")
        self.argparser.add_argument(
            "--ball_bearing_diameter", action="store", type=float, default=12.8,
            help="diameter of the ball bearing in mm (actual size plus a little bit of space; +0.3 works fine)")
        self.argparser.add_argument(
            "--axle_buffer_space", action="store", type=float, default=20.0,
            help="buffer space added on top of the structural height so the axle can be trimmed/positioned freely in mm")

        # Candle holders
        self.argparser.add_argument(
            "--candle_holder_base_inner_diameter", action="store", type=float, default=45.0,
            help="inner diameter of the candle holder base in mm")
        self.argparser.add_argument(
            "--candle_holder_ring_thickness", action="store", type=float, default=4.0,
            help="wall thickness of the candle holder ring in mm")
        self.argparser.add_argument(
            "--candle_holder_arm_length", action="store", type=float, default=15.0,
            help="length of the candle holder arm in mm")

        # Rotor
        self.argparser.add_argument(
            "--wing_count", action="store", type=int, default=10,
            help="number of wings on the rotor")
        self.argparser.add_argument(
            "--wing_angle", action="store", type=float, default=-45.0,
            help="angle of the wings in degrees (45 for optimal clockwise rotation, -45 for counter-clockwise)")

        # Fences
        self.argparser.add_argument(
            "--fence_width_shrink_factor", action="store", type=float, default=0.1,
            help="factor by which the fence width is shrunk")
        self.argparser.add_argument(
            "--fence_height_to_wall_ratio", action="store", type=float, default=0.25,
            help="ratio of fence height to wall height")

    def parseArgs(self, args=None):
        Boxes.parseArgs(self, args)

        # Derived values
        self.floors = self.figure_floor_count + 1
        self.candle_base_diameter = self.candle_holder_base_inner_diameter + self.candle_holder_ring_thickness
        self.figures_per_dish_per_floor = {1: 4, 2: 3}
        self.figure_placement_length = self.figure_finger_hole_count * self.thickness * 6
        self.base_edge_length: dict[int, float] = {}
        self.base_edge_length[-1] = self.base_plate_edge_length
        self.base_segment_height: dict[int, float] = {}
        self.base_hole_diameter: dict[int, float] = {}
        self.base_hole_diameter[0] = self.ball_bearing_diameter
        self.side_width: dict[int, float] = {}
        self.side_segment_height: dict[int, float] = {}

        assert abs(self.wing_angle) < 80

        if self.use_wood_axle:
            wood_axle_height_bottom = 20.0
            wood_axle_guidance_distance = 10
            wood_axle_height_top = 65.0
            self.wood_axle_box_width = self.thickness * 3
            self.wood_axle_height_bottom = self.side_heights[1] - (wood_axle_height_bottom - 2 * self.thickness)
            self.wood_axle_height_top_extra = max(0, wood_axle_height_top - 4 * self.thickness - 2 * wood_axle_guidance_distance)

    def calculate_floor_details(self):
        for floor in range(self.floors + 2):
            if floor == 0:
                _r, height, _width = self.regularPolygon(self.edge_count, side=self.base_edge_length[-1])
            else:
                _r, height, width = self.regularPolygon(self.edge_count, h=self.base_segment_height[floor-1] - self.floor_step_reduction)
            height -= self.floor_height_cut
            _r, height, width = self.regularPolygon(self.edge_count, h=height)
            self.base_edge_length[floor] = width
            self.base_segment_height[floor] = height

            height -= self.floor_to_wall_space
            radius, height, width = self.regularPolygon(self.edge_count, h=height)
            self.side_width[floor] = width
            self.side_segment_height[floor] = height

        for floor in range(1, self.floors + 1):
            if floor < self.floors:
                self.base_hole_diameter[floor] = 2 * (self.side_segment_height[floor+1] - self.floor_step_reduction)
            else:
                self.base_hole_diameter[floor] = self.floor_topmost_axle_hole_diameter

    def resetX(self):
        """Reset the x coordinate to 0 while keeping the current y coordinate.

        This ensures that every new row of parts starts at x=0 instead of
        continuing at the end of the previous row. Uses native ctx methods
        only: the frame is always a pure translation at this point, so we
        read its translation column and zero out the x component via the
        public ``translate``/``move_to`` API.
        """
        # At resetX time the current point is (0, 0) in a pure-translation
        # frame T(tx, ty), so the absolute point is _m @ (0, 0) = (tx, ty).
        tx, _ty = self.ctx._m @ (0, 0)
        # Zero out the x translation while preserving y by composing the
        # inverse x-translation onto the current frame.
        self.ctx.translate(-tx, 0)
        # Reset the current point to (0, 0) in the new frame.
        self.ctx.move_to(0, 0)

    def render(self):
        self.calculate_floor_details()
        d = DoubleFingerJointEdge(self, self.edges["f"].settings)
        self.addPart(d)
        t = TripleFingerJointEdge(self, self.edges["f"].settings)
        self.addPart(t)

        self.move(0, 10, "down", before=True)
        self.render_axle_height_info()
        self.resetX()
        for floor in range(-1, self.floors+1):
            self.render_base_for_floor(floor)
            self.resetX()
        for floor in range(1, self.floors + 1):
            self.render_floor_walls(floor)
            self.resetX()
        self.render_candle_holder_arm()
        self.resetX()
        self.render_candle_holder_base()
        self.resetX()
        self.render_candle_holder_ring()
        self.resetX()
        self.render_top_walls()
        self.resetX()
        self.render_top_plate()
        self.resetX()
        if self.use_wood_axle:
            self.render_wood_axles()
            self.resetX()
        self.render_rotor_plates()
        self.resetX()
        self.render_wings()
        self.resetX()
        self.render_figure_bases()

    def render_figure_bases(self):
        for floor, num_figures in self.figures_per_dish_per_floor.items():
            for n in range(num_figures):
                self.rectangularWall(
                        self.figure_placement_length,
                        self.thickness,
                        edges='feee',
                        label=f'Figure base for floor {floor}',
                        move='down',
                )

    def render_rotor_plates(self):
        side = (self.thickness * 2 + # finger hole
                self.thickness * 2) # space left and right of hole
        height = (
                self.thickness + # bottom to finger hole
                self.thickness + # space to 45° finger hole
                self.thickness * 2 + # 45° finger hole
                self.thickness) # space after 45° finger hole

        _poly_radius, poly_height, _poly_width = self.regularPolygon(corners=self.wing_count, side=side)

        def add_wall_finger_holes():
            with self.saved_context():
                self.moveTo(side/2 - self.thickness*2, height/2 + self.thickness*1.5, degrees=0)
                self.fingerHolesAt(0, 0, self.thickness * 4, angle=0)
            with self.saved_context():
                self.moveTo(side/2, height/2 - self.thickness*0.5, degrees=self.wing_angle)
                self.moveTo(-self.thickness*2)
                self.fingerHolesAt(0, 0, self.thickness * 4, angle=0)

        # rotor side
        for n in range(self.wing_count):
            if n == math.floor(self.wing_count/2):
                label = 'Rotor wheel side ('
                label += 'counter-' if self.wing_angle < 0 else ''
                label += 'clockwise)'
            else:
                label = ''
            self.rectangularWall(
                    label=label,
                    x=side,
                    y=height,
                    edges='fefe',
                    move='down right' if n == 0 else 'right',
                    callback=[partial(add_wall_finger_holes)],
                    )

        self.resetX()
        self.regularPolygonWall(
                corners=self.wing_count,
                side=side,
                edges='F',
                hole=self.axle_diameter,
                move='down right')
        if self.labels:
            self.text('Rotor bottom plate', -2*side, 2*side, align="middle center", color=Color.ANNOTATIONS, fontsize=4)

        self.regularPolygonWall(
                corners=self.wing_count,
                side=side,
                edges='f',
                move='right')
        if self.labels:
            self.text('Rotor middle plate', -2*side, 2*side, align="middle center", color=Color.ANNOTATIONS, fontsize=4)

        self.regularPolygonWall(
                corners=self.wing_count,
                side=side,
                edges='F',
                move='right')
        if self.labels:
            self.text('Rotor top plate', -2*side, 2*side, align="middle center", color=Color.ANNOTATIONS, fontsize=4)

        self.resetX()

    def render_wings(self):
        side = (self.thickness * 2 + self.thickness * 2)
        _poly_radius, poly_height, _poly_width = self.regularPolygon(corners=self.wing_count, side=side)
        finger_width = self.thickness * 2 + self.burn
        finger_length = self.thickness * 3 + self.burn
        wing_len = self.side_segment_height[1] + self.candle_holder_arm_length + self.candle_base_diameter - poly_height
        max_width = 50
        min_width = max_width/3
        width_diff = (max_width - min_width)/2
        side_len = math.sqrt(wing_len**2 + width_diff**2)
        angle = 180 - math.degrees(math.atan(wing_len / width_diff))
        rounded_corner = 5
        alpha = 180 - 90 - (180-angle)/2
        shrink = math.sin(math.radians(alpha)) * rounded_corner / math.sin(math.radians((180-angle)/2))
        move = 'down'
        for n in range(self.wing_count):
            self.move(side_len + finger_length, max_width, move, before=True)
            with self.saved_context():
                self.edges['e'](side_len - shrink)
                self.corner(90 - angle)
                self.corner(90)
                self.edges['e']((min_width - finger_width)/2)
                self.corner(-90)
                self.edges['e'](finger_length)
                self.corner(90)
                self.edges['e'](finger_width)
                self.corner(90)
                self.edges['e'](finger_length)
                self.corner(-90)
                self.edges['e']((min_width - finger_width)/2)
                self.corner(90)
                self.corner(90 - angle)
                self.edges['e'](side_len - shrink)
                self.corner(angle, rounded_corner)
                self.edges['e'](max_width - 2*shrink)
                self.corner(angle, rounded_corner)
                if self.labels:
                    self.text('Wing', side_len/2, max_width/2, align="middle center", color=Color.ANNOTATIONS, fontsize=4)
            self.move(side_len + finger_length, max_width, move, before=False)

    def render_wood_axles(self):
        move = 'down'
        # bottom and top:
        def add_hole(d):
            self.hole(self.wood_axle_box_width/2, self.wood_axle_box_width/2, d=d)
        for n in range(3):
            hole = 0 if n == 0 else self.axle_diameter
            self.rectangularWall(
                        label='box axles',
                        x=self.wood_axle_box_width,
                        y=self.wood_axle_box_width,
                        edges='FFFF',
                        move=move,
                        callback=[partial(add_hole, hole)],
                        )

        for idx, h in enumerate(self.side_heights[1:-1]):
            bottom_edge_a = 'F'
            bottom_edge_b = 'd'
            top_edge_a = 'd'
            top_edge_b = 'F'
            if idx == 0:
                # bottom
                bottom_edge_a = 't'
                bottom_edge_b = 't'
                h = self.wood_axle_height_bottom
            elif idx == self.floors-1:
                # top
                h += self.wood_axle_height_top_extra
                top_edge_a = 't'
                top_edge_b = 't'
            for n in range(2):
                self.rectangularWall(
                        label='box axles',
                        x=self.wood_axle_box_width,
                        y=h,
                        edges=f'{bottom_edge_a}F{top_edge_a}F',
                        move=move,
                        )
            for n in range(2):
                self.rectangularWall(
                        label='box axles',
                        x=self.wood_axle_box_width,
                        y=h,
                        edges=f'{bottom_edge_b}f{top_edge_b}f',
                        move=move,
                        )

    def render_axle_height_info(self):
        if not self.labels:
            return
        height = sum(self.side_heights) + self.thickness * (self.floors+2) + self.axle_buffer_space

        text_width = 50
        text_height = 10
        self.move(text_width, text_height, 'down', before=True)
        self.text(f"Axle height: {height}", 0, 0, fontsize=5, color=Color.ANNOTATIONS)
        self.move(text_width, text_height, 'down', before=False)

    def render_base_for_floor(self, floor):
        def add_finger_holes_at(h, angle=0, middle_space=0, shrink=0):
            _r, poly_segment_height, poly_segment_width = self.regularPolygon(self.edge_count, h=h)
            self.moveTo(-0.5*poly_segment_width, -poly_segment_height)
            for edge in range(self.edge_count):
                self.moveTo(poly_segment_width, degrees=360/self.edge_count)
                self.moveTo(shrink/2, 0)
                # note: should you ever have to change this logic, always keep
                # in mind all related parts such as walls and fences
                self.fingerHolesAt(0, 0, poly_segment_width-middle_space/2-shrink, angle=angle)
                self.moveTo(-shrink/2, 0)
            self.moveTo(0.5*poly_segment_width, poly_segment_height)

        def add_dish_support_finger_holes():
            self.moveTo(-(self.wood_axle_box_width+self.thickness)/2, -(self.wood_axle_box_width+self.thickness)/2)
            edges = 4
            for n in range(edges):
                self.moveTo(self.thickness/2)
                self.fingerHolesAt(0, 0, self.wood_axle_box_width, angle=0)
                self.moveTo(self.thickness/2)
                self.moveTo(self.wood_axle_box_width, degrees=360/edges)
        callbacks = [partial(self.render_dish, floor)]
        if floor < self.floors:
            # finger holes for next floor, except for the top-most floor:
            callbacks.append(partial(add_finger_holes_at, h=self.side_segment_height[max(1, floor+1)], shrink=self.wall_space_per_side*2))
        else:
            # finger holes for top-most floor:
            assert self.edge_count == 6, "using the polygon width here is probably only correct for n=6; need to calculate proper triangle sides otherwise"
            callbacks.append(partial(add_finger_holes_at, h=self.side_segment_height[floor+1], angle=360/self.edge_count, middle_space=self.floor_topmost_axle_hole_diameter))
        # finger holes for previous floor:
        if floor >= 1 and floor <= self.floors:
            callbacks.append(partial(add_finger_holes_at, h=self.side_segment_height[floor], shrink=self.wall_space_per_side*2))
        fence_width = None
        if floor >= 1 and floor < self.floors:
            # fence
            fence_segment_height = self.side_segment_height[floor]+2*self.thickness
            _r, _height, fence_width = self.regularPolygon(self.edge_count, h=fence_segment_height)
            fence_shrink = self.fence_width_shrink_factor * fence_width
            fence_width -= fence_shrink
            callbacks.append(partial(add_finger_holes_at, h=fence_segment_height, shrink=fence_shrink))
        if self.use_wood_axle and floor >= 1 and floor < self.floors:
            callbacks.append(partial(add_dish_support_finger_holes))
        self.regularPolygonWall(
                corners=self.edge_count,
                side=self.base_edge_length[floor],
                hole=self.base_hole_diameter.get(floor),
                callback=[lambda *args: [cb() for cb in callbacks]],
                move='down')
        if self.labels:
            self.text(f'Floor {floor}', self.base_edge_length[floor], self.base_edge_length[floor], align="middle center", color=Color.ANNOTATIONS, fontsize=4)

        if fence_width:
            for n in range(self.edge_count):
                self.render_fence(floor, fence_width)

        if not self.use_wood_axle:
            # render a support dish to prevent the main dish from moving
            # to the bottom due to its weight
            self.move(self.floor_support_dish_diameter*2, self.floor_support_dish_diameter*2, 'down', before=True)
            self.render_dish(floor, is_support_dish=True)
            self.move(self.floor_support_dish_diameter*2, self.floor_support_dish_diameter*2, 'down', before=False)

    def render_fence(self, floor, fence_width):
        fence_height = self.fence_height_to_wall_ratio * self.side_heights[floor+1]
        self.move(fence_width, fence_height, 'down', before=True)
        with self.saved_context():
            self.edges['f'](fence_width)
            self.corner(90)
            self.edges['e'](fence_height)
            self.corner(90)
            outer_col = self.thickness*2
            self.edges['e'](outer_col)
            self.corner(90)
            outer_col_height = 5
            self.edges['e'](outer_col_height)
            self.corner(-90)
            self.edges['e'](fence_width - outer_col*2)
            self.corner(-90)
            self.edges['e'](outer_col_height)
            self.corner(90)
            self.edges['e'](outer_col)
            self.corner(90)
            self.edges['e'](fence_height)
            col_width = self.thickness
            hole_width = self.thickness
            num_cols_guess = (fence_width - 2 * outer_col - col_width) / (col_width + hole_width)
            num_cols = math.floor(num_cols_guess)
            num_holes = num_cols + 1
            adj = fence_width - 2 * outer_col - num_cols*col_width - num_holes * hole_width
            adj_per_hole = adj/num_holes
            hole_width += adj_per_hole
            self.moveTo(-(fence_height - self.thickness * 3), outer_col)
            col_height = fence_height - self.thickness * 4
            for n in range(num_holes):
                self.rectangularHole(0, 0, col_height, hole_width, center_x=False, center_y=False)
                with self.saved_context():
                    # The pieces we cut out are rather dangerous as they may
                    # block the laser head. Therefore, cut it in pieces to make
                    # them less dangerous:
                    self.moveTo(0, 0, degrees=90)
                    for n in (0, 1):
                        self.moveTo(0, -(col_height/3))
                        self.set_source_color(Color.INNER_CUT)
                        self.ctx.line_to(hole_width, 0)
                        self.ctx.stroke()
                self.moveTo(0, hole_width + col_width)
        if self.labels:
            self.text(f'Floor {floor} fence', fence_width/2, outer_col_height/2, align="middle center", color=Color.ANNOTATIONS, fontsize=4)
        self.move(fence_width, fence_height, 'down', before=False)

    def render_dish(self, floor, is_support_dish=False):
        d = self.base_hole_diameter.get(floor)
        if not d or floor < 1 or floor >= self.floors:
            return
        d -= self.floor_to_dish_space * 2
        if is_support_dish:
            d = self.floor_support_dish_diameter
        self.hole(0, 0, d=d)
        self.hole(0, 0, d=self.axle_diameter)
        if is_support_dish:
            if self.labels:
                self.text(f'Floor {floor} support dish', 0, 0, align="middle center", color=Color.ANNOTATIONS, fontsize=4)
            # Support dishes do not need finger holes for figures:
            return
        num_figures = self.figures_per_dish_per_floor.get(floor)
        if not num_figures:
            return
        only_even = False
        if num_figures == 2:
            num_figures = 4
            only_even = True
        _r, height, width = self.regularPolygon(num_figures, h=d/2 - self.figure_to_dish_edge_space[floor-1])
        with self.saved_context():
            self.moveTo(width/2, -height)
            for n in range(num_figures):
                self.moveTo(0, 0, 360/num_figures)
                self.moveTo((width-self.figure_placement_length)/2, 0)
                if not only_even or n % 2 == 0:
                    self.fingerHolesAt(0, 0, self.figure_placement_length, 0)
                self.moveTo(self.figure_placement_length)
                self.moveTo((width-self.figure_placement_length)/2, 0)

    def render_top_walls(self):
        rect_length = self.thickness * 4
        assert self.edge_count == 6, "using the width here is probably only correct for n=6"
        a = self.side_width[self.floors+1] - self.floor_topmost_axle_hole_diameter/2 - rect_length
        b = self.side_heights[-1]
        c = math.sqrt(a**2 + b**2)
        angle = math.degrees(math.acos((b**2 + c**2 - a**2)/(2 * b * c)))
        move = 'down right'
        piece_height = b + 2 * self.edges['f'].margin()
        for n in range(self.edge_count):
            if n > 0:
                move = 'right'
            self.move(a + rect_length, piece_height, move, before=True)
            with self.saved_context():
                # Finger joints are painted outside the designated area, therefore
                # we shift accordingly:
                self.moveTo(0, self.edges['f'].margin())
                self.edges['f'](a + rect_length)
                self.corner(90)
                self.edges['e'](b)
                self.corner(90)
                self.edges['f'](rect_length)
                self.corner(90 - angle)
                self.edges['e'](c)
                self.moveTo(0, 0, degrees=90 + angle)
                if self.labels:
                    self.text('Top wall', rect_length, 5, align="middle center", color=Color.ANNOTATIONS, fontsize=4)
            self.move(a + rect_length, piece_height, move, before=False)

    def render_top_plate(self):
        rect_length = self.thickness * 4
        move = 'down'
        self.resetX()

        # Shift the top plate down so its top edge clears the top wall ring bottom 'f' edge
        self.moveTo(0, -2)

        def cb():
            self.hole(0, 0, d=self.axle_guidance_hole_diameter)
            length = self.floor_topmost_axle_hole_diameter/2 + rect_length
            for edge in range(self.edge_count):
                self.moveTo(0, 0, degrees=60)
                with self.saved_context():
                    self.fingerHolesAt(length, 0, rect_length, angle=180)

        side = self.floor_topmost_axle_hole_diameter/2 + rect_length + self.thickness
        self.regularPolygonWall(
                corners=self.edge_count,
                side=side,
                hole=self.axle_guidance_hole_diameter,
                callback=[partial(cb)],
                move=move)
        if self.labels:
            self.text('Top plate', side, side, align="middle center", color=Color.ANNOTATIONS, fontsize=4)

    def render_floor_walls(self, floor):
        def add_finger_holes(*args):
            if floor > 1:
                return
            old_fingerjoint_space = self.fingerHolesAt.settings.space
            self.fingerHolesAt.settings.space = self.thickness*1.4
            self.fingerHolesAt(self.side_width[floor]/2, 0, self.side_heights[floor], 90)
            self.fingerHolesAt.settings.space = old_fingerjoint_space

        def add_window(*args):
            if floor <= 1:
                return
            space = self.thickness*5
            with self.saved_context():
                self.set_source_color(Color.INNER_CUT)
                self.moveTo(space/2, space/2)
                self.edges['e'](self.side_heights[floor] - 2 * self.wall_space_per_side - space)
                self.corner(90)
                self.edges['e'](self.side_width[floor] - 2 * self.wall_space_per_side - space)
                # Idea: Add gothic style?
                # http://www.unterricht.kunstbrowser.de/downloads/gotikgrundkonstruktionen.pdf
                self.corner(90)
                self.edges['e'](self.side_heights[floor] - 2 * self.wall_space_per_side - space)
                self.corner(90)
                self.edges['e'](self.side_width[floor] - 2 * self.wall_space_per_side - space)

        for n in range(self.edge_count):
            if n == 0:
                move_floor = 'down right'
            else:
                move_floor = 'right'
            self.rectangularWall(
                    label=f'Floor {floor-1}-to-{floor} wall',
                    x=self.side_width[floor] - 2 * self.wall_space_per_side,
                    y=self.side_heights[floor],
                    edges=f'{floor == 1 and "d" or "f"}efe',
                    move=move_floor,
                    callback=[partial(add_finger_holes), partial(add_window)],
                    )

    def render_candle_holder_arm(self):
        w = self.candle_base_diameter+self.candle_holder_arm_length
        h = self.side_heights[1]
        move = 'down right'
        for n in range(self.edge_count):
            if n > 0:
                move = 'right'
            self.move(w + self.edges['f'].margin()*2, h + self.edges['f'].margin(), move, before=True)
            self.edges['e'](w-h)
            self.corner(90)
            old_fingerjoint_space = self.fingerHolesAt.settings.space
            self.fingerHolesAt.settings.space = self.thickness*1.4
            self.edges['d'](h)
            self.fingerHolesAt.settings.space = old_fingerjoint_space
            self.corner(90)
            self.edges['e'](self.candle_holder_arm_length)
            self.edges['f'](self.candle_base_diameter)
            self.corner(90)
            self.corner(90, h)
            if self.labels:
                self.text('Candle holder arm', 0, h/2, align="middle center", color=Color.ANNOTATIONS, fontsize=4)
            self.move(w + self.edges['f'].margin()*2, h + self.edges['f'].margin(), move, before=False)

    def render_candle_holder_base(self):
        d = self.candle_base_diameter

        def add_finger_holes(*args):
            self.fingerHolesAt(-d/2, 0, d, 0)

        for n in range(self.edge_count):
            self.parts.disc(
                    d,
                    label='Candle holder base',
                    move='down right' if n == 0 else 'right',
                    callback=add_finger_holes,
                    )

    def render_candle_holder_ring(self):
        d = self.candle_base_diameter

        def add_hole(*args):
            self.hole(0, 0, d=d - 2 * self.candle_holder_ring_thickness)

        for n in range(self.edge_count):
            self.parts.disc(
                    d,
                    label='Candle holder ring',
                    move='down right' if n == 0 else 'right',
                    callback=add_hole,
                    )


class DoubleFingerJointEdge(FingerJointEdge):
    char = 'd'
    description = "Finger Joint with double length"
    positive = True

    def fingerLength(self, angle):
        fingerlength, spacerecess = FingerJointEdge.fingerLength(self, angle)
        return fingerlength + self.settings.thickness, spacerecess


class TripleFingerJointEdge(FingerJointEdge):
    char = 't'
    description = "Finger Joint with triple length"
    positive = True

    def fingerLength(self, angle):
        fingerlength, spacerecess = FingerJointEdge.fingerLength(self, angle)
        return fingerlength + self.settings.thickness * 2, spacerecess
