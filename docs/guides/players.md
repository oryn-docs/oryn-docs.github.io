# Players and cameras

## A player

*Player* in the Hierarchy adds a character that can be controlled at once. Any other object becomes a player with *Add component > Player*. A model with clips for walking and running gets its animations by itself.

| Input | |
|---|---|
| ++w++ ++a++ ++s++ ++d++, left stick | Move |
| ++space++ | Jump |
| ++shift++ | Run faster |
| ++c++ | Crouch |
| ++alt++ | Walk slowly |

The Inspector has its speeds, how high it jumps, and which steps and slopes it can climb. All of them can be changed by scripts, too:

```python
self.entity.player.move_speed = 9
self.entity.player.set(jump_height=3, air_control=0.8)
if self.entity.grounded:
    print("on the ground")
```

A player pushes loose objects out of its way, rides on lifts, and stays down while there is no room to stand up.

## Cameras

*Camera* adds one. *View* in the Inspector decides what it shows:

- **Fixed**: from where it stands. As a child of a car, it goes along with the car.
- **Follow the player**: from a fixed distance.
- **First person**, **Third person**: turned by the mouse or the right stick. In third person, *Avoid walls* brings it closer when something is in between.

Give a third person camera a **Focus** and it turns by itself to keep that object in sight, while the player still moves freely. That is how games lock on to an enemy. Scripts choose it while playing, and `None` gives the view back to the mouse:

```python
from oryn import Entity, Script, game, input


class LockOn(Script):
    """On the player: a key keeps the nearest enemy in sight."""
    view: Entity  # the camera

    def update(self, dt):
        if not input.pressed("Lock"):
            return
        near = game.tagged("enemy", self.entity.position, 20)
        self.view.camera.focus = None if self.view.camera.focus else next(iter(near), None)
```

Without any camera, the view circles around the player.

Turn off **Perspective** for a strategy game seen from above, or a 2D game seen from the side: things are then the same size at any distance, and *Height* is how many metres fit from the top to the bottom.

A camera can also draw into a picture, for [screens and maps](screens.md).

`game.turn_view(direction)` turns the player's view in first and third person, as if the mouse had done it. Use it after somebody comes through a door to another place, so that they look away from the door.

## Several cameras

The camera that *started last* is shown. Each has a start time, a duration (0: until another one starts) and a time to glide to it (0: a cut). This opens with two shots, then glides into the player's eyes:

| Camera | View | Starts at | Lasts | Glide |
|---|---|---|---|---|
| Eyes | First person | 0 | 0 | 1 |
| Shot 1 | Fixed | 0 | 3 | 0 |
| Shot 2 | Fixed | 3 | 4 | 2 |

Scripts switch with `game.view_camera(camera, blend=1)`, and back with `game.view_camera(None)`. See the [cutscene recipe](../scripting/recipes.md#short-cutscene).
