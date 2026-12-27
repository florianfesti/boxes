# Copyright (C) 2013-2016 Florian Festi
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


class FanHole(Boxes):
    """Hole pattern for mounting a fan"""

    ui_group = "Holes"

    def __init__(self) -> None:
        Boxes.__init__(self)

        self.argparser.add_argument(
            "--diameter",  action="store", type=float, default=80,
            help="diameter of the fan hole")
        self.argparser.add_argument(
            "--mounting_holes",  action="store", type=float, default=3,
            help="diameter of the fan mounting holes")
        self.argparser.add_argument(
            "--mounting_holes_inset",  action="store", type=float, default=5,
            help="distance of the fan mounting holes from the outside")
        self.argparser.add_argument(
            "--arms",  action="store", type=int, default=10,
            help="number of arms")
        self.argparser.add_argument(
            "--inner_disc",  action="store", type=float, default=.2,
            help="relative size of the inner disc")
        self.argparser.add_argument(
            "--style",  action="store", type=str, default="CW Swirl",
            choices=["CW Swirl", "CCW Swirl", "Hole"],
            help="Style of the fan hole")


    def arc(self, d, a):
        r = abs(1/math.cos(math.radians(90-a/2))*d/2)
        self.corner(-a/2)
        self.corner(a, r)
        self.corner(-a/2)

    def swirl(self, r, ri_rel=.1, n=20):
        ri = ri_rel * r
        ao = 360 / n * 0.8
        angle = math.radians(ao)

        # With the outer arc starting at (r, 0), both sides meet at (0, ri).
        # Use the same chord components for the lengths and directions.
        d1 = math.hypot(r, ri)
        a1 = math.degrees(math.atan2(ri, r))
        dx = r * math.cos(angle)
        dy = r * math.sin(angle) - ri
        d2 = math.hypot(dx, dy)
        a_i2 = math.degrees(math.atan2(dy, dx))
        a3 = a1 + a_i2
        a2 = 90 + a_i2 - ao

        self.moveTo(0, -r, 180)

        for i in range(n):
            with self.saved_context():
                self.corner(-ao, r)
                self.corner(-a2)
                self.arc(d2, -90)
                self.corner(-180+a3)
                self.arc(d1, 85)
                self.corner(-90-a1)

            self.moveArc(-360./n, r)

    def render(self):
        r_h = self.mounting_holes / 2
        d = self.diameter
        inset = self.mounting_holes_inset

        for px in (inset, d-inset):
            for py in (inset, d-inset):
                self.hole(px, py, r_h)
        self.moveTo(d/2, d/2)

        if self.style == "CW Swirl":
            self.ctx.scale(-1, 1)
            self.swirl(d/2, self.inner_disc, self.arms)
        elif self.style == "CCW Swirl":
            self.swirl(d/2, self.inner_disc, self.arms)
        else: #Hole
            self.hole(0, 0, d=d)
