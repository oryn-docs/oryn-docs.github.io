from oryn import Script, game


class Gem(Script):
    """Turns, and is collected by a player who touches it."""
    turn_speed = 90.0  # degrees per second

    def update(self, dt):
        self.entity.rotate((0, 1, 0), self.turn_speed * dt)

    def on_trigger_enter(self, event):
        if not event.other or not event.other.player:
            return
        print("Collected", self.entity.name)
        game.play_sound("../sounds/chime.wav", position=self.entity.position)
        self.entity.destroy()
