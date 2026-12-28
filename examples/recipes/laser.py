from oryn import Script, game


class Laser(Script):
    """Reports what is in front of it (along -Z), once for each object."""
    reach = 20.0  # metres

    def start(self):
        self.last = None

    def update(self, dt):
        hit = game.raycast(self.entity.position, self.entity.forward, self.reach, ignored=self.entity)
        seen = hit.entity if hit else None
        if seen and seen != self.last:
            print(f"{seen.name} is {hit.distance:.1f} m away")
        self.last = seen
