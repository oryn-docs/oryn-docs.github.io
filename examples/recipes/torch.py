from oryn import Script, game, input


class Torch(Script):
    """Belongs on a light. Switched by the action "Torch", which is made in View > Input Mapping."""
    brightness = 12.0

    def start(self):
        self.on = True

    def update(self, dt):
        if input.pressed("Torch"):
            self.on = not self.on
            self.entity.light.intensity = self.brightness if self.on else 0
