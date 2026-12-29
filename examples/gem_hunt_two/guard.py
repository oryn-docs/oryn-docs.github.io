from oryn import Script, game


class Guard(Script):
    """Wanders about, follows whoever it sees, and sends them back to the start when it catches them."""
    sight = 6.0   # metres
    reach = 1.0   # metres at which a player is caught

    def start(self):
        self.prey = None
        self.wander()

    def wander(self):
        place = game.random_walkable(self.entity.position, 8)
        if place and not self.prey:
            self.entity.go_to(place)

    def on_arrive(self, event):
        if not self.prey:
            game.after(1.0, self.wander)

    def sees(self, hero):
        way = hero.position - self.entity.position
        if way.length > self.sight:
            return False
        hit = game.raycast(self.entity.position, way, way.length, ignored=self.entity)
        return hit is None or hit.entity == hero

    def update(self, dt):
        heroes = game.find("Game").get_script("Players").heroes
        seen = [h for h in heroes if h and self.sees(h)]
        nearest = min(seen, key=lambda h: h.position.distance(self.entity.position), default=None)
        if nearest and nearest.position.distance(self.entity.position) < self.reach:
            nearest.position = (0, 1, 7)
        elif nearest != self.prey:
            self.prey = nearest
            if nearest:
                self.entity.navigator.target = nearest
            else:
                self.entity.stop()
                self.wander()
