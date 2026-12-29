---
description: A character that walks by itself and catches the player.
---

# 4. A guard

## The character

1. Drag `mannequin.glb` from the Assets panel into the yard, name it `Guard`, and put it at −7, 0.92, −2.
2. Give it a red *Tint* under *Material*, so that nobody mistakes it for the player.
3. *Add component > Navigator*. It now walks by itself wherever a script sends it, with the right animations. Set its speed to 3.2; the player runs at 5.9.

*View > Walkable Ground* shows in blue where it can go. The engine works this out from the floor and all static objects, so the walls are left out.

![The walkable ground is shown in blue, with gaps around the walls](../img/walkable.webp){ width="990" height="592" }

## Its behaviour

Add a new script `guard`, and choose *Player 1* for `player` in the Inspector afterwards:

```python title="guard.py"
--8<-- "gem_hunt/guard.py"
```

The guard does one of two things:

- **Wander**: `game.random_walkable` finds a place nearby that can be reached, and `go_to` walks there. `on_arrive` is called when it is there, and after a second it goes on. Use `game.after` for pauses, never `time.sleep`: that would stop the whole game.
- **Chase**: while it sees the player, its navigator follows the player around all corners.

It *sees* the player if they are near enough and a **ray** from the guard to the player hits nothing else first. That is what the hiding places are for.

`game.load_scene(game.scene)` loads the current scene again: everything starts over.

!!! example "Try this"
    - Duplicate the guard. Each copy decides for itself.
    - Give one of them a larger `sight`, or a higher speed in its *Navigator*.
    - Let the guard only see what is in front of it. Models look along +Z, so `-self.entity.forward` is where it looks: `way.normalized.dot(-self.entity.forward) > 0.5` is true within 60 degrees.

[Next: a pause menu](5-pause-menu.md){ .md-button .md-button--primary }
