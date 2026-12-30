from oryn import Script, Vec3

class SlowDoor(Script):
    """Opens upwards when something comes, and closes again."""
    height = 2.5  # how far it opens
    stays = 2.0   # seconds that it stays open

    def start(self):
        self.closed = self.entity.position
        self.busy = False

    def on_trigger_enter(self, event):
        if self.busy:
            return
        self.busy = True
        yield self.entity.move_to(self.closed + Vec3(0, self.height, 0), seconds=1)
        yield self.stays
        yield self.entity.move_to(self.closed, seconds=1)
        self.busy = False
