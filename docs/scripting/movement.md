---
description: Positions, forces, velocities and ray casts.
---

# Moving and physics

There are two ways to move something. Choose by what should happen when something is in the way.

| | Set the position | Use forces and velocity |
|---|---|---|
| For | Doors, lifts, gems, cameras | Balls, crates, everything that falls |
| *Physics* | None, *Static* or *Trigger* | *Dynamic* |
| When something is in the way | It goes there anyway | It collides |

## Setting the position

```python title="lift.py"
--8<-- "recipes/lift.py"
```

- `towards(target, distance)` never goes past the target. `lerp(target, 0.5)` is a point in between.
- `entity.rotate((0, 1, 0), 45)` turns around an axis; `entity.look_at(point, model=True)` turns a model to a point. Leave `model` out for lights and cameras.
- `position` is where it is in the world, `local_position` where it is relative to its parent.

## Forces

```python
ball.velocity = (0, 5, 0)          # so fast from now on, in metres per second
ball.apply_impulse((0, 3, -3))     # one push, such as a kick or an explosion
engine.apply_force((0, 0, -200))   # for this frame: call it in every update
```

Heavy things need more: an impulse divided by the mass is the change of speed.

```python title="launcher.py"
--8<-- "recipes/launcher.py"
```

## What is in front of me?

A **ray cast** returns the first body on a line: for shots, for line of sight, or to find the ground.

```python title="laser.py"
--8<-- "recipes/laser.py"
```

`hit.entity` is `None` if it is the endless floor of the scene. `ignored` leaves out the object itself, and `layers=["Walls"]` everything outside of some [collision layers](../guides/physics.md#collision-layers).
