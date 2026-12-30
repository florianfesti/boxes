# Copyright (C) 2013-2019 Florian Festi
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

from boxes.walledges import _WallMountedBox


class WallDrill(_WallMountedBox):
    """Holds a drill to a wall"""

    def __init__(self) -> None:
        super().__init__()

        # remove cli params you do not need
        self.buildArgParser(h=100)
        # Add non default cli params if needed (see argparse std lib)
        self.argparser.add_argument(
            "--width",  action="store", type=float, default=100.0,
            help="width of the back panel")
        self.argparser.add_argument(
            "--hook_inside_diameter",  action="store", type=float, default=70.0,
            help="Hook's inside diameter")
        self.argparser.add_argument(
            "--hook_thickness",  action="store", type=float, default=30.0,
            help="Hook's thickness")

    def side(self, move=None):
        t = self.thickness
        h = self.h
        hid = self.hook_inside_diameter
        ht = self.hook_thickness

        radius = hid / 2
        outside_radius = radius + ht
        inside_hook_length = 0 #hc - ht - (radius * 2)
        total_length = hid + (ht * 2)

        tw = self.edges["b"].spacing() + total_length

        if self.move(tw, h, move, True):
            return

        self.moveTo(self.edges["b"].margin())
        self.polyline(
            self.edges["b"].startWidth() + hid + (ht * 2) - outside_radius - t,
            (90, outside_radius),
            0,
            (180, ht / 2), # U-turn with radius of half hook's thickness
            0,
            (-90, radius),
            inside_hook_length,
            (-90, radius),
            h - radius - ht - ht,
            (90, ht),
            0,
            90
        )

        self.edges["b"](h)

        self.fingerHolesAt(-ht * 1.75, 5, ht * 2, 35)

        self.move(tw, h, move)

    def render(self):
        self.generateWallEdges()

        t = self.thickness
        h = self.h
        ht = self.hook_thickness

        self.side(move="up")
        self.side(move="right mirror")
        w = self.width
        self.flangedWall(w, h, flanges=[10, 2*t, 0, 2*t], edges="eeee",
                         r=2*t,
                         callback=[lambda:(self.wallHolesAt(1.5*t, 0, h, 90), self.wallHolesAt(w+2.5*t, 0, h, 90))],
                         move="right")

        self.rectangularWall(w, ht * 2, "efef", move="left down")
