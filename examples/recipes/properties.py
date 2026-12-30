from typing import Literal

from oryn import Entity, Script, Vec3


class Lamp(Script):
    """Shows every kind of value that the Inspector can edit."""
    brightness = 4.0               # a number with decimals
    blinks = 3                     # a whole number
    enabled = True                 # a checkbox
    label = "Hall"                 # a text
    offset = Vec3(0, 2, 0)         # three numbers
    owner: Entity | None = None    # an object of the scene
    mood: Literal["calm", "wild"] = "calm"  # one of these texts
    times = [0.5, 1.5]             # a list

    _secret = 1     # starts with _: not shown
    MAX_BLINKS = 9  # all capitals: not shown

    def start(self):
        if self.enabled:
            self.entity.light = {"intensity": self.brightness}
        print(self.label, "belongs to", self.owner.name if self.owner else "nobody")
