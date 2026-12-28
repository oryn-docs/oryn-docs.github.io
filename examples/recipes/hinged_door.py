from oryn import Script


class HingedDoor(Script):
    """Belongs on a trigger area. Opens the door beneath it in the hierarchy while someone is inside."""
    angle = 90.0  # degrees

    def start(self):
        self.inside = 0
        self.door = self.entity.children[0]
        # With less damping, it would swing past its goal.
        self.door.joint.set(motor="position", goal=0, damping=2)

    def on_trigger_enter(self, event):
        if event.other and event.other.player:
            self.inside += 1
            self.door.joint.goal = self.angle

    def on_trigger_exit(self, event):
        if event.other and event.other.player:
            self.inside -= 1
            if self.inside == 0:
                self.door.joint.goal = 0
