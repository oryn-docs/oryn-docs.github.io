from oryn import Script, Vec3, game


class Launcher(Script):
    """Throws a ball every few seconds, and removes it again."""
    interval = 1.0            # seconds
    push = Vec3(0, 6, -4)     # newton seconds

    def start(self):
        game.every(self.interval, self.throw)

    def throw(self):
        if not self.entity:  # timers go on when their entity is gone
            return
        ball = game.spawn("Sphere", self.entity.position + (0, 1, 0), scale=0.4,
                          name="Ball", material={"color": (1, 0.5, 0.1)})
        ball.apply_impulse(self.push)
        game.after(3, ball.destroy)
