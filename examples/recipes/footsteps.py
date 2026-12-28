import random

from oryn import Script, game


class Footsteps(Script):
    """Plays a sound for every event "step" of the animation, each time a little different."""
    sound = "../sounds/footstep.wav"

    def on_animation(self, event):
        if event.text == "step":
            game.play_sound(self.sound, volume=0.5, pitch=random.uniform(0.9, 1.1),
                            position=self.entity.position)
