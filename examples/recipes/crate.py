from oryn import Script


class Crate(Script):
    """Breaks when it is hit hard enough."""
    strength = 5.0  # metres per second that it withstands

    def on_collision(self, event):
        if event.speed > self.strength:
            self.entity.particles = {"effect": "smoke", "rate": 0}
            self.entity.burst(40)
            self.entity.destroy()
