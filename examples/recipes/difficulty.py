from oryn import Script, game

SPEED = {"Easy": 2.0, "Normal": 3.0, "Hard": 4.5}


class Difficulty(Script):
    """Belongs on an enemy with a Navigator. Needs a setting "difficulty" with the choices Easy, Normal and Hard."""

    def start(self):
        self.adjust()

    def on_setting(self, event):
        if event.name == "difficulty":
            self.adjust()

    def adjust(self):
        self.entity.navigator.speed = SPEED[game.settings["difficulty"]]
