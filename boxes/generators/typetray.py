# Copyright (C) 2013-2014 Florian Festi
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
from pathlib import Path

from boxes import *
from boxes import Color, edges
from boxes.lids import LidSettings, _TopEdge


class FingerHoleEdgeSettings(edges.Settings):
    """Settings for FingerHoleEdge
Values:
* absolute_params

 * radius : 10.0 : maximal radius (in mm)
 * absolute_depth : 0.0 : depth of the hole in mm (in addition to the relative)
 * absolute_width : 0.0 : width of the hole in mm (in addition to the relative)
 * relative_depth : 0.0 : depth of the hole as fraction of the wall
 * relative_width : 0.3 : width of the hole as fraction of the wall width

"""
    absolute_params = {
        "radius": 10.,
        "absolute_depth": 0.0,
        "relative_depth" : 0.9,
        "absolute_width" : 0.0,
        "relative_width" : 0.3,
    }

    wallheight = 0.0

class FingerHoleEdge(edges.BaseEdge):
    """An edge with room to get your fingers around cards"""

    char = "A"

    def __call__(self, length, **kw):

        width = min(self.settings.absolute_width + length * self.settings.relative_width, length)
        depth = min(self.settings.absolute_depth + self.settings.wallheight * self.settings.relative_depth, self.settings.wallheight)

        r = min(width/2, depth, self.settings.radius)

        if depth < 1e-9 or width < 1e-9:
            self.boxes.edge(length, tabs=2)
            return
        poly = (((length - width) / 2, 1), 90, depth-r, (-90, r))
        self.polyline(*poly, (width - 2*r, 1), *reversed(poly))


class TypeTray(_TopEdge):
    """Type tray - allows only continuous walls"""

    ui_group = "Tray"
    # CompartmentBox reuses the wall callbacks without TypeTray's parser.
    organizer_height = 0.0
    description = """
For bottles or vials, use one section in each direction, bottom edge F
and top edge e. Set organizer_height to the distance between the top
faces of the floor and organizer plate. Fit both panels into the walls
before closing the tray. The largest grid with material around every hole
is centered on the plate. A positive Y offset shifts it away from the front
grip and may reduce the row count.
"""

    def __init__(self) -> None:
        Boxes.__init__(self)
        self.addTopEdgeSettings(fingerjoint={"surroundingspaces": 0.5},
                                roundedtriangle={"outset" : 1})
        self.addSettingsArgs(LidSettings)
        self.buildArgParser("sx", "sy", "h", "hi", "outside", "bottom_edge",
                            "top_edge")
        self.addSettingsArgs(FingerHoleEdgeSettings)

        self.argparser.add_argument(
            "--back_height",  action="store", type=float, default=0.0,
            help="additional height of the back wall - e top edge only")
        self.argparser.add_argument(
            "--radius",  action="store", type=float, default=0.0,
            help="radius for strengthening side walls with back_height")
        self.argparser.add_argument(
            "--gripheight", action="store", type=float, default=30,
            dest="gh", help="height of the grip hole in mm")
        self.argparser.add_argument(
            "--gripwidth", action="store", type=float, default=0,
            dest="gw", help="width of th grip hole in mm (zero for no hole)")
        self.argparser.add_argument(
            "--handle", type=boolarg, default=False, help="add handle to the bottom (changes bottom edge in the front)")
        self.argparser.add_argument(
            "--fingerholes", action="store", type=str, default="none",
            choices=["none", "inside-only", "front", "back", "front-and-back"],
            help="Decide which outer walls should have finger hole, too")

        organizer = self.argparser.add_argument_group("Circular organizer")
        organizer.add_argument(
            "--organizer_height", type=float, default=self.organizer_height,
            help="height of the plate surface above the floor in mm (0 disables it)")
        organizer.add_argument(
            "--organizer_diameter", type=float, default=25,
            help="finished hole diameter in mm")
        organizer.add_argument(
            "--organizer_x_spacing", type=float, default=30,
            help="horizontal center spacing in mm")
        organizer.add_argument(
            "--organizer_y_spacing", type=float, default=30,
            help="front to back center spacing in mm")
        organizer.add_argument(
            "--organizer_y_offset", type=float, default=0,
            help="shift rows from center in mm (positive towards the back)")

        label_group = self.argparser.add_argument_group("Compartment Labels")
        label_group.add_argument(
            "--text_size", action="store", type=int, default=12,
            help="Textsize in mm for the traycontent")
        label_group.add_argument(
            "--text_alignment", action="store", type=str, default="left",
            choices=['left', 'center', 'right'],
            help="Text Alignment")
        label_group.add_argument(
            "--text_distance_x", action="store", type=float, default=2.0,
            help="Distance in X from edge of tray in mm. Has no effect when text is centered.")
        label_group.add_argument(
            "--text_distance_y", action="store", type=float, default=2.0,
            help="Distance in Y from edge of tray in mm.")
        label_group.add_argument(
            "--text_at_front", action="store", type=boolarg, default=False,
            help="Start compartement labels on the front")
        if self.UI == "web":
            label_group.add_argument(
                "--label_text", action="store", type=str, default="\n",
                help="Every line is the text for one compartment. Beginning with front left")
        else:
            label_group.add_argument(
                "--label_file", action="store", type=argparse.FileType('r'),
                help="file with compartment labels. One line per compartment")

    @property
    def fingerholedepth(self):
        if self.fingerholes == 'custom':
            return self.fingerhole_depth
        elif self.fingerholes == 'regular':
            a = self.h/4
            if a < 35:
                return a
            else:
                return 35
        elif self.fingerholes == 'deep':
            return self.h-self.thickness-10
        elif self.fingerholes == 'none':
            return 0

    def xSlots(self):
        posx = -0.5 * self.thickness
        for x in self.sx[:-1]:
            posx += x + self.thickness
            posy = 0
            for y in self.sy:
                self.fingerHolesAt(posx, posy, y)
                posy += y + self.thickness

    def ySlots(self):
        posy = -0.5 * self.thickness
        for y in self.sy[:-1]:
            posy += y + self.thickness
            posx = 0
            for x in reversed(self.sx):
                self.fingerHolesAt(posy, posx, x)
                posx += x + self.thickness

    def organizerAxis(self, span, pitch, offset=0):
        diameter = self.organizer_diameter
        if pitch <= diameter:
            raise ValueError("Organizer spacing must exceed the hole diameter")
        # Leave positive stock even when the last hole would just touch an edge.
        available = span - diameter - 2 * abs(offset) - 1e-9
        if available <= 0:
            raise ValueError("Organizer hole and offset do not fit inside the plate")
        count = math.ceil(available / pitch)
        start = (span - (count - 1) * pitch) / 2 + offset
        return [start + i * pitch for i in range(count)]

    def organizerGrid(self, x, y, cutout):
        if len(self.sx) != 1 or len(self.sy) != 1:
            raise ValueError("Organizer requires a single undivided tray")
        if self.bottom_edge != "F" or self.handle:
            raise ValueError("Organizer requires bottom edge F without a handle")
        if self.top_edge != "e" or self.back_height or self.lid.settings.style != "none":
            raise ValueError("Organizer requires an open tray with top edge e and equal wall heights")

        joint = self.edges["f"].settings
        if not all(math.isfinite(v) for v in (
                x, y, self.h, self.thickness, self.burn, joint.width, joint.play,
                joint.finger, joint.space, joint.surroundingspaces,
                self.organizer_diameter, self.organizer_x_spacing,
                self.organizer_y_spacing, self.organizer_y_offset)):
            raise ValueError("Organizer dimensions must be finite")
        if self.organizer_diameter <= max(0, 2 * self.burn):
            raise ValueError("Organizer diameter must be positive and exceed twice the burn")

        center = self.organizer_height - self.thickness / 2
        half = max(self.thickness, joint.width + joint.play) / 2
        if self.thickness <= 0 or joint.width + joint.play <= max(0, 2 * self.burn):
            raise ValueError("Organizer needs positive material and usable slot width")
        for span in (x, y):
            fingers, leftover = self.edges["f"].calcFingers(span, None)
            # FingerHoles uses a half-span finger on short edges.
            if not fingers and span <= max(0.75 * self.thickness, 4 * joint.play):
                raise ValueError("Organizer edge too short for a finger joint")
            finger = joint.finger if fingers else span / 2
            if (joint.finger <= 0 or finger + joint.play <= max(0, 2 * self.burn)
                    or joint.space <= joint.play or leftover <= joint.play):
                raise ValueError("Organizer slots must clear each other and wall edges")
        if center - half <= max(0, joint.play / 2) or center + half >= self.h:
            raise ValueError("Organizer must clear the floor joints and top rim")
        if self.gw:
            if not (0 < self.gw < x and 0 < 2 * self.gh < self.h):
                raise ValueError("Grip must fit inside the front wall")
            if center + half >= self.h - 2 * self.gh and center - half <= self.h - self.gh:
                raise ValueError("Organizer intersects the front grip")
        if self.fingerholes in ("front", "back", "front-and-back"):
            depth = cutout.absolute_depth + cutout.wallheight * cutout.relative_depth
            width = cutout.absolute_width + x * cutout.relative_width
            if width > 0 and center + half >= self.h - depth:
                raise ValueError("Organizer intersects a finger cutout")

        return (self.organizerAxis(x, self.organizer_x_spacing),
                self.organizerAxis(y, self.organizer_y_spacing, self.organizer_y_offset))

    def organizerSlots(self, length):
        self.fingerHolesAt(0, self.organizer_height - self.thickness / 2, length, 0)

    def xHoles(self):
        if self.organizer_height:
            self.organizerSlots(self.sx[0])
        posx = -0.5 * self.thickness
        for x in self.sx[:-1]:
            posx += x + self.thickness
            self.fingerHolesAt(posx, 0, min(self.h, self.hi))

    def yHoles(self):
        if self.organizer_height:
            self.organizerSlots(self.sy[0])
        posy = -0.5 * self.thickness
        for y in self.sy[:-1]:
            posy += y + self.thickness
            self.fingerHolesAt(posy, 0, min(self.h, self.hi))

    def gripHole(self):
        if not self.gw:
            return

        x = sum(self.sx) + self.thickness * (len(self.sx) - 1)
        r = min(self.gw, self.gh) / 2.0
        self.rectangularHole(x / 2.0, self.gh * 1.5, self.gw, self.gh, r)

    def textCB(self):
        ## declare text-variables
        textsize = self.text_size
        texty = self.hi - textsize - self.text_distance_y
        if self.text_alignment == 'center':
            texty -= self.fingerholedepth
        textdistance = self.sx[0] + self.thickness

        ## Generate text-fields for each tray
        for n in range(len(self.sx)):
            # Break for-loop if further list is empty
            if self.textnumber >= len(self.textcontent):
                break

            textx = n * (self.sx[0] + self.thickness)
            # Calculate textposition
            if self.text_alignment == 'left':
                textx += self.text_distance_x
            elif  self.text_alignment == 'center':
                textx += self.sx[0] / 2
            elif self.text_alignment == 'right':
                textx += self.sx[0] - self.text_distance_x

            # Generate text
            self.text(
                f"{self.textcontent[self.textnumber]}",
                textx,
                texty,
                0,
                align=self.text_alignment,
                fontsize=textsize,
                color=Color.ETCHING)
            self.textnumber +=1

    def render(self):
        if not math.isfinite(self.organizer_height) or self.organizer_height < 0:
            raise ValueError("organizer_height must be finite and non-negative")
        if self.outside:
            self.sx = self.adjustSize(self.sx)
            self.sy = self.adjustSize(self.sy)
            self.h = self.adjustSize(self.h, e2=False)
            if self.hi:
                self.hi = self.adjustSize(self.hi, e2=False)

        x = sum(self.sx) + self.thickness * (len(self.sx) - 1)
        y = sum(self.sy) + self.thickness * (len(self.sy) - 1)
        h = self.h
        sameh = not self.hi
        hi = self.hi = self.hi or h
        t = self.thickness

        s = FingerHoleEdgeSettings(self.thickness, True,
                **self.edgesettings.get("FingerHoleEdge", {}))
        s.wallheight = 0 if self.fingerholes == "none" else self.hi
        if self.organizer_height:
            columns, rows = self.organizerGrid(x, y, s)
        p = FingerHoleEdge(self, s)
        self.addPart(p)

        # outer walls
        b = self.bottom_edge
        tl, tb, tr, tf = self.topEdges(self.top_edge)
        self.closedtop = self.top_edge in "fFhŠ"

        ignore_widths = [1, 6]
        if self.top_edge in "ik":
            self.edges[self.top_edge].settings.style = "flush_inset"
            ignore_widths = [1, 3, 4, 6]

        bh = self.back_height if self.top_edge in "eG" else 0.0

        self.textcontent = []
        if hasattr(self, "label_text"):
            self.textcontent = self.label_text.splitlines()
        else:
            if self.label_file:
                with Path(self.label_file).open() as f:
                    self.textcontent = f.readlines()
        self.textnumber = 0

        # x sides

        self.ctx.save()

        # floor
        if b != "e":
            if self.handle:
                self.rectangularWall(x, y, "ffYf", callback=[self.xSlots, self.ySlots], move="up", label="bottom")
            else:
                self.rectangularWall(x, y, "ffff", callback=[self.xSlots, self.ySlots], move="up", label="bottom")

        if self.organizer_height:
            def perforate():
                for cx in columns:
                    for cy in rows:
                        self.hole(cx, cy, d=self.organizer_diameter)

            self.rectangularWall(x, y, "ffff", callback=[perforate],
                                 move="up", label="organizer")

        # front
        if self.text_at_front:
            frontCBs = [lambda:(self.textCB(), self.xHoles()),
                        None, self.gripHole]
        else:
            frontCBs = [self.xHoles, None, self.gripHole]

        # finger holes at front wall
        if not self.closedtop and \
           self.fingerholes in ("front", "front-and-back"):
            tf = edges.SlottedEdge(self, self.sx[::-1], "A")

        if bh:
            self.rectangularWall(
                x, h, ["f" if self.handle else b, "f", tf, "f"],
                callback=frontCBs, move="up", label="front")
        else:
            self.rectangularWall(
                x, h, ["f" if self.handle else b, "F", tf, "F"],
                callback=frontCBs, ignore_widths=[] if self.handle else ignore_widths,
                move="up", label="front")


        # Inner walls

        be = "f" if b != "e" else "e"
        le = "f" if self.hi <= self.h else edges.CompoundEdge(self, "ef", [self.hi-self.h, self.h])
        re = "f" if self.hi <= self.h else edges.CompoundEdge(self, "fe", [self.h, self.hi-self.h])

        ######
        for i in range(len(self.sy) - 1):

            e = [edges.SlottedEdge(self, self.sx, be), re,
                 edges.SlottedEdge(self, self.sx[::-1], "A", slots=0.5 * hi), le]

            if self.closedtop and sameh:
                e = [edges.SlottedEdge(self, self.sx, be), re,
                     edges.SlottedEdge(self, self.sx[::-1], "f", slots=0.5 * hi), le]

            self.rectangularWall(x, hi, e, move="up", callback=[self.textCB],
                                 label=f"inner x {i+1}")

        # back

        # finger holes at back wall
        if not self.closedtop and \
           self.fingerholes in ("back", "front-and-back"):
            tb = edges.SlottedEdge(self, self.sx[::-1], "A")

        if bh:
            self.rectangularWall(x, h+bh, [b, "f", tb, "f"],
                                 callback=[self.xHoles],
                                 ignore_widths=[],
                                 move="mirror up", label="back")
        else:
            self.rectangularWall(x, h, [b, "F", tb, "F"],
                                 callback=[self.xHoles],
                                 ignore_widths=ignore_widths,
                                 move="mirror up", label="back")

        # top / lid
        if self.closedtop and sameh:
            e = "FFFF" if self.top_edge == "f" else "ffff"
            self.rectangularWall(x, y, e, callback=[
                self.xSlots, self.ySlots], move="up", label="top")
        else:
            self.drawLid(x, y, self.top_edge)
        self.lid(x, y, self.top_edge)

        self.ctx.restore()
        self.rectangularWall(x, hi, "ffff", move="right only")

        # y walls

        # outer walls - left/right

        if bh:
            self.trapezoidSideWall(
                y, h, h+bh, [b, "h", "e", "h"],
                radius=self.radius, callback=[self.yHoles, ],
                move="up", label="left side")
            self.trapezoidSideWall(
                y, h+bh, h, [b, "h", "e", "h"], radius=self.radius,
                callback=[self.mirrorX(self.yHoles, y), ],
                move="up", label="right side")
        else:
            self.rectangularWall(
                y, h, [b, "f", tl, "f"], callback=[self.yHoles, ],
                ignore_widths=[6] if self.handle else [1, 6],
                move="up", label="left side")
            self.rectangularWall(
                y, h, [b, "f", tr, "f"],
                callback=[self.mirrorX(self.yHoles, y), ],
                ignore_widths=[1] if self.handle else [1, 6],
                move="up", label="right side")

        # inner walls
        for i in range(len(self.sx) - 1):
            e = [edges.SlottedEdge(self, self.sy, be, slots=0.5 * hi),
                 re, "e", le]
            if self.closedtop and sameh:
                e = [edges.SlottedEdge(self, self.sy, be, slots=0.5 * hi), re,
                     edges.SlottedEdge(self, self.sy[::-1], "f"), le]
            self.rectangularWall(y, hi, e, move="up", label=f"inner y {i+1}")
