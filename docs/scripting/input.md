# Input

Scripts ask for **actions** such as *Jump* or *Fire*, not for keys. Which keys belong to an action is set in *View > Input Mapping*. So the same script works with a keyboard and a gamepad.

![The Input Mapping window](../img/input-mapping.webp){ width="456" height="512" }

*Move*, *Look*, *Jump*, *Sprint*, *Crouch* and *Walk* control the [player](../guides/players.md). To add your own, type a name under *New action*, then press *Add a key* and the key. The mapping belongs to the scene; *Use for all scenes of the project* makes it that of the whole game.

```python title="torch.py"
--8<-- "recipes/torch.py"
```

| | |
|---|---|
| `input.pressed("Fire")` | True only in the frame in which it goes down: shots, switches, menus |
| `input.held("Fire")` | True for as long as it is down: accelerating, aiming |
| `input.released("Fire")` | True only in the frame in which it is let go |
| `input.value("Move")` | Two numbers from −1 to 1, to the right and forward, for sticks |
| `input.motion("Look")` | How far the mouse has moved in this frame |

Players can change the keys for themselves if you [allow it](../guides/settings.md). Your scripts don't notice: they ask for actions.

## Vibration

```python
input.vibrate(strong=0.8, weak=0.3, seconds=0.25)
```

Shakes the gamepad, with its heavy and its light motor from 0 to 1. It works with gamepads that behave like those of an Xbox. Players can turn it off with the setting [`vibration`](../guides/settings.md).

## Several players

When [several play together](../guides/multiplayer.md#what-players-do), `self.entity.input` is the same for the player that an object belongs to.

You don't need any of this to make a character walk: the *Player* component does that by itself.

!!! note
    The name has to be the same as in the Input Mapping, including capitals.
