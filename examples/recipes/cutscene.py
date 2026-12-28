from oryn import Entity, Script, game


class Cutscene(Script):
    """Belongs on a trigger area. Shows another camera for a while when the player comes in."""
    camera: Entity | None = None
    seconds = 3.0

    def on_trigger_enter(self, event):
        if self.camera and event.other and event.other.player:
            game.view_camera(self.camera, blend=1)
            game.after(self.seconds, lambda: game.view_camera(None, blend=1))
