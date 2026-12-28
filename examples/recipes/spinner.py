from oryn import Script


class Spinner(Script):
    """Turns around its upright axis."""
    speed = 90.0  # degrees per second

    def update(self, dt):
        self.entity.rotate((0, 1, 0), self.speed * dt)
