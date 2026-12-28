from oryn import Script, Vec3


class Lift(Script):
    """Goes back and forth between two places."""
    way = Vec3(0, 3, 0)  # from its place to the other one
    speed = 1.0          # metres per second

    def start(self):
        self.places = [self.entity.position + self.way, self.entity.position]

    def update(self, dt):
        self.entity.position = self.entity.position.towards(self.places[0], self.speed * dt)
        if self.entity.position == self.places[0]:
            self.places.reverse()
