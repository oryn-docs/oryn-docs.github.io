from oryn import Script, Vec3, game


class HouseDoor(Script):
    """Turns around its hinge while the player is close."""
    angle = 90.0     # degrees
    speed = 180.0    # degrees per second
    distance = 2.5   # metres

    def start(self):
        self.closed = self.entity.local_rotation
        self.turned = 0.0

    def update(self, dt):
        player = game.find("Player")
        near = player and player.position.distance(self.entity.position) < self.distance
        step = self.speed * dt
        self.turned = min(self.turned + step, self.angle) if near else max(self.turned - step, 0)
        self.entity.local_rotation = self.closed + Vec3(0, self.turned, 0)
