---
description: Positions, forces, velocities, ray casts, and finding what is near.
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
- `entity.move_to(place, seconds=2)` goes there [by itself](time.md).
- `entity.rotate((0, 1, 0), 45)` turns around an axis; `entity.look_at(point, model=True)` turns a model to a point. Leave `model` out for lights and cameras.
- `position` is where it is in the world, `local_position` where it is relative to its parent.

## Forces

```python
ball.velocity = (0, 5, 0)          # so fast from now on, in metres per second
ball.apply_impulse((0, 3, -3))     # one push, such as a kick or an explosion
engine.apply_force((0, 0, -200))   # for this moment: call it in every fixed_update
```

Physics moves in steps, always 60 per second, however many pictures the graphics card draws. What pushes a body again and again belongs into `fixed_update`, which is called before each step. In `update`, the same push would act a little differently on every computer.

```python
def fixed_update(self, dt):
    self.entity.apply_force(self.entity.forward * 200)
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

A ray is thin: it finds a way between the bars of a fence. To know whether something with a size fits through, or what a sword hits, let a ball or a box move along instead:

```python
hit = game.sweep(self.entity.position, self.entity.forward, 2, radius=0.4, ignored=self.entity)
hit = game.sweep(start, (0, 0, -1), 5, box=(2, 1, 0.1))
```

## What is near?

`game.overlap` returns all objects whose bodies reach into a ball or a box, such as everything that an explosion reaches:

```python
for other in game.overlap(self.entity.position, radius=5, ignored=self.entity):
    away = other.position - self.entity.position
    other.apply_impulse(away.normalized * 10)
```

It counts bodies, wherever their middle is. `game.tagged("enemy", near=..., radius=...)` goes by [tags](world.md#tags) and positions, and also finds what has no physics.

To see what a script looks at, [draw it into the world](debugging.md#drawing-into-the-world).
