from oryn import Script, game


class Health(Script):
    """Makes a bar on the screen and loses health in hard collisions."""
    maximum = 100

    def start(self):
        self.health = self.maximum
        self.bar = game.spawn(name="Health bar", ui={
            "kind": "bar", "anchor": (0, 1), "offset": (40, -40), "size": (400, 28),
            "min": 0, "max": self.maximum, "value": self.health, "fill_color": (0.9, 0.2, 0.2)})

    def hurt(self, amount):
        self.health = max(0, self.health - amount)
        self.bar.ui.value = self.health
        if self.health == 0:
            game.load_scene(game.scene)

    def on_collision(self, event):
        if event.speed > 8:
            self.hurt(event.speed * 2)
