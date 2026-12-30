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

from boxes import *
import math


class FramedBox(Boxes):
    """A box in which every face is a frame"""

    ui_group = "Box"

    description = """This box is more of a building block than a finished item.
Use a vector graphics program (like Inkscape) to add any features."""

    def __init__(self) -> None:
        Boxes.__init__(self)
        self.addSettingsArgs(edges.FingerJointSettings)
        self.addSettingsArgs(
            edges.DoveTailSettings, size=3, depth=0.9, radius=0.05, angle=40
        )
        self.buildArgParser("x", "y", "h", "outside")
        self.argparser.add_argument(
            "--frame_thickness",
            type=float,
            default=16,
            help="Thickness of the frame pieces",
        )
        self.argparser.add_argument(
            "--left",
            action="store",
            type=boolarg,
            default=True,
            help="Is the left face a frame or solid?",
        )
        self.argparser.add_argument(
            "--front",
            action="store",
            type=boolarg,
            default=True,
            help="Is the front face a frame or solid?",
        )
        self.argparser.add_argument(
            "--right",
            action="store",
            type=boolarg,
            default=True,
            help="Is the right face a frame or solid?",
        )
        self.argparser.add_argument(
            "--back",
            action="store",
            type=boolarg,
            default=True,
            help="Is the bback face a frame or solid?",
        )
        self.argparser.add_argument(
            "--top",
            action="store",
            type=boolarg,
            default=True,
            help="Is the top face a frame or solid?",
        )
        self.argparser.add_argument(
            "--bottom",
            action="store",
            type=boolarg,
            default=True,
            help="Is the bottom face a frame or solid?",
        )
        self.argparser.add_argument(
            "--verbose_label",
            action="store",
            type=boolarg,
            default=True,
            help="Label display",
        )
        self.argparser.add_argument(
            "--base_holes",
            action="store",
            type=boolarg,
            default=False,
            help="Label display",
        )
        self.argparser.add_argument(
            "--is_open",
            action="store",
            type=boolarg,
            default=False,
            help="Label display",
        )

    def render(self):
        x, y, h = self.x, self.y, self.h

        if self.outside:
            x = self.adjustSize(x)
            y = self.adjustSize(y)
            h = self.adjustSize(h)

        self.adjustedFrameThickness = self.frame_thickness - self.thickness
        self.alfa = (
            math.atan(self.frame_thickness / self.adjustedFrameThickness)
            * 180
            / math.pi
        )
        self.beta = 90 - self.alfa

        postfix = " wall" if self.verbose_label else ""
        self.labels = {
            "right": "Right" if self.verbose_label else "R",
            "left": "Left" if self.verbose_label else "L",
            "top": "Top" if self.verbose_label else "T",
            "bottom": "Bottom" if self.verbose_label else "B",
            "front": "Front" if self.verbose_label else "F",
            "back": "Back" if self.verbose_label else "BK",
        }
        vertical_edges_code = "ffff"
        top_edge_char = "E" if self.is_open else "F"
        edges_codes_closedbox = {
            "horizontal": f"Ff{top_edge_char}f",
            "deep": f"FF{top_edge_char}F",
            "top": vertical_edges_code,
            "bottom": vertical_edges_code,
        }
        edges_codes_basedbox = {
            "horizontal": f"ff{top_edge_char}f",
            "deep": f"fF{top_edge_char}F",
            "top": vertical_edges_code,
            "bottom": "hhhh",
        }
        edges_codes = edges_codes_basedbox if self.base_holes else edges_codes_closedbox

        label = f"{self.labels['front']}{postfix}"
        edges_code = edges_codes["deep"]
        if self.front:
            self.splitRectangularWall(x, h, edges_code, move="right", label=label)
        else:
            self.rectangularWall(x, h, edges_code, move="right", label=label)

        label = f"{self.labels['right']}{postfix}"
        edges_code = edges_codes["horizontal"]
        if self.right:
            self.splitRectangularWall(
                y,
                h,
                edges_code,
                move="up",
                label=label,
                wallHeight=h + self.thickness + self.spacing if not self.front else 0,
            )
        else:
            self.rectangularWall(y, h, edges_code, move="up", label=label)

        label = f"{self.labels['left']}{postfix}"
        if self.left:
            self.splitRectangularWall(y, h, edges_code, label=label)
        else:
            self.rectangularWall(y, h, edges_code, label=label)

        label = f"{self.labels['back']}{postfix}"
        edges_code = edges_codes["deep"]
        if self.back:
            self.splitRectangularWall(
                x,
                h,
                edges_code,
                move="left up",
                label=label,
                wallHeight=h + self.thickness + self.spacing if not self.left else 0,
            )
        else:
            self.rectangularWall(x, h, edges_code, move="left up", label=label)

        if not self.is_open:
            label = f"{self.labels['top']}{postfix}"
            edges_code = edges_codes["top"]
            if self.top:
                self.splitRectangularWall(x, y, edges_code, move="right", label=label)
            else:
                self.rectangularWall(x, y, edges_code, move="right", label=label)

        label = f"{self.labels['bottom']}{postfix}"
        edges_code = edges_codes["bottom"]
        if self.bottom:
            self.splitRectangularWall(x, y, edges_code, label=label)
        else:
            self.rectangularWall(x, y, edges_code, label=label)

    def splitRectangularWall(self, w, h, edges, move=None, label=None, wallHeight=0):
        overallWidth = max(w, h) + self.thickness * 2
        overallHeight = (
            wallHeight or (self.frame_thickness + self.thickness + self.spacing / 2) * 4
        )
        if self.move(overallWidth, overallHeight, move, before=True):
            return
        edges = [self.edges.get(e, e) for e in edges]
        edges += edges  # append for wrapping around
        DOVE_TAIL_CHARS = "dD"
        faceLabel = [
            self.labels["bottom"],
            self.labels["right"],
            self.labels["top"],
            self.labels["left"],
        ]
        for i, l in enumerate((w, h, w, h)):
            self.pieceOfFrame(
                edges,
                i,
                l,
                self.frame_thickness,
                DOVE_TAIL_CHARS[i % 2],
                f"{label}-{faceLabel[i]}",
            )
        self.move(overallWidth, overallHeight, move)

    def pieceOfFrame(self, edges, i, l, thickness, dove_tail_char, label):
        edge = edges[i]
        prev_edge = edges[i - 1]
        next_edge = edges[i + 1]
        previous_end = prev_edge.endWidth()
        next_start = next_edge.startWidth()
        current_start = edge.startWidth()
        current_end = edge.endWidth()
        pieceWidth = l + previous_end + next_start
        pieceHeight = thickness
        char = edge.char
        if char == "f":
            self.moveTo(0, self.thickness)
        diagonal = math.sqrt(2) * thickness
        top_length = pieceWidth - 2 * thickness
        delta = 45
        t = self.thickness
        diagonal1 = diagonal2 = diagonal
        angle1 = angle2 = delta
        if current_end == 0:
            pieceHeight -= t
            if next_start == 0 or previous_end == 0:
                diagonal -= math.sqrt(2) * t
                diagonal1 = diagonal2 = diagonal
                if next_start == 0:
                    top_length += t
                if previous_end == 0:
                    top_length += t
        if current_end > next_start:
            angle1 = self.alfa
            adjustedHeight = self.frame_thickness
            top_length += t
            diagonal1 = adjustedHeight / math.sin(angle1 / 180 * math.pi)
        elif current_end < next_start:
            angle1 = self.beta
            adjustedHeight = self.adjustedFrameThickness
            diagonal1 = adjustedHeight / math.sin(angle1 / 180 * math.pi)
        if current_start > previous_end:
            angle2 = self.alfa
            top_length += t
            adjustedHeight = self.frame_thickness
            diagonal2 = adjustedHeight / math.sin(angle2 / 180 * math.pi)
        elif current_start < previous_end:
            angle2 = self.beta
            adjustedHeight = self.adjustedFrameThickness
            diagonal2 = adjustedHeight / math.sin(angle2 / 180 * math.pi)

        if char == "h":
            extra_h = t
            pieceHeight += extra_h
            diagonal1 = diagonal2 = math.sqrt(2) * pieceHeight
            top_length -= 2 * extra_h
            pieceWidth -= extra_h
        if self.move(pieceWidth, pieceHeight, "up", before=True):
            return
        self.edge(previous_end)
        edge(l)
        self.edge(next_start)
        self.corner(180 - angle1)
        self.edges[dove_tail_char](diagonal1)
        self.corner(angle1)
        self.edges["e"](top_length)
        self.corner(angle2)
        self.edges[dove_tail_char](diagonal2)
        self.corner(180 - angle2)
        self.move(pieceWidth, pieceHeight, "up", label=f"{label}-{char}")
