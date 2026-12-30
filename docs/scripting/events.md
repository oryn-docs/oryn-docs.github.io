---
description: All functions that the engine calls, such as start, update and on_collision, and what they get.
---

# When functions are called

Give your class any of these functions, and the engine calls them. None is required.

| Function | Called |
|---|---|
| `start(self)` | At the start of the game, or when the object is created. All other scripts exist already |
| `update(self, dt)` | In every frame, before things move. `dt` is the time since the last frame in seconds |
| `fixed_update(self, dt)` | Before each step of the physics, always 60 times per second. For [what pushes bodies](movement.md#forces) |
| `on_collision(self, event)` | Something hits the object: `event.other`, `event.speed`, `event.point` |
| `on_collision_end(self, event)` | They no longer touch |
| `on_trigger_enter(self, event)` | Something comes into its trigger area, or it goes into one |
| `on_trigger_exit(self, event)` | … and leaves it |
| `on_click(self, event)` | A button was clicked, on this object or beneath it |
| `on_change(self, event)` | A slider or toggle was moved: `event.entity.ui.value`; or somebody writes in a text field: `event.entity.ui.text` |
| `on_setting(self, event)` | The player has changed a [setting](../guides/settings.md), in all scripts: `event.name` |
| `on_connected(self, event)`, `on_disconnected(self, event)` | This game hosts or has joined another one, or the connection has ended; see [Playing together](../guides/multiplayer.md) |
| `on_player_join(self, event)`, `on_player_leave(self, event)` | `event.name` came or went |
| `on_message(self, event)` | A script elsewhere has [sent something](../guides/multiplayer.md#messages): `event.name`, `event.data`, `event.player` |
| `on_animation(self, event)` | The animation reached an event, such as a step: `event.text` |
| `on_sound_end(self, event)` | Its sound has ended |
| `on_arrive(self, event)` | Its navigator is there, or `event.text == "unreachable"` |
| `on_joint_break(self, event)` | Its joint broke |
| `on_load(self)` | A [saved game](saving.md) was loaded; instead of `start` |
| `on_destroy(self)` | It has just been removed. Not when the game stops |

`event` is explained [in the reference](api/events.md).

## The order in a frame

1. Input is read
2. Timers of `game.after` and `game.every`
3. `update` of all scripts
4. What [takes a while](time.md): `move_to`, `change`, and functions with `yield`
5. Physics: things move and collide, with `fixed_update` before each step
6. The events of this frame: `on_collision`, `on_trigger_enter`…
7. Cameras, then the picture

## Listening to other objects

The functions above are for the script's own object. `game.on` listens to any other, or to all:

```python
def start(self):
    self.crashes = game.on("collisionBegin", self.crashed)        # all collisions
    game.on("triggerEnter", self.reached, self.finish)            # only those of one object

def crashed(self, event):
    if event.speed > 10:
        print("What a crash!")
        game.off(self.crashes)  # that was enough
```

`game.off` ends it. It also ends by itself when the object is destroyed that you listen to, or the one that the script belongs to.
[All types of events](api/events.md#types-of-events)

## Talking to each other

To call a function of another script, get it from its object by the name of its class:

```python
self.door.get_script("Door").open()
```
