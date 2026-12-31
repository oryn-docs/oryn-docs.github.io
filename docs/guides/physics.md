# Physics and joints

Add *Physics* to let an object take part in collisions. It has the shape of its mesh, or [a simpler one](#shapes); without a mesh, it is an invisible box of its scale.

| Body | |
|---|---|
| **Static** | Stays where it is: walls, floors. Scripts can still move it, such as a lift |
| **Dynamic** | Falls, rolls, and can be pushed. *Mass*, *Friction* and *Bounce* decide how |
| **Trigger** | An area that stops nothing and reports [what enters and leaves](../scripting/events.md) |

Bodies beneath a dynamic one in the hierarchy become a part of it, so a table can be made of five boxes. Gravity is under *Environment*.

## Shapes

*Shape* under *Physics* can replace the shape of the mesh by a **box, sphere, capsule, cylinder** or **hull** (as if wrapped in foil). Simple shapes are faster, and often better: a tree is only in the way with its trunk, and a barrel in the shape of a capsule doesn't get caught on edges. *Size* and *Place* are parts of the object's size, so 1 is as large as the object.

Detailed models that don't move collide as a simpler version of themselves, which is right within a centimetre. For what players squeeze past all the time, such as doors, a box is still better: it is faster, and nobody gets caught on the handle.

*View > Collision Shapes* shows what everything really collides as, also while you play:

![Collision shapes: green walls, an orange door and barrel, yellow gems, and blue figures](../img/collision.webp){ width="990" height="592" }

Green is static, orange dynamic, yellow a trigger and blue a player. What is behind something else is faint.

## Bodies that can't tip over

*Can't move* and *Can't turn* keep a dynamic body from moving or turning along some axes of the world. Without turning around X and Z, a crate can be pushed and spun, but never falls on its side. Without moving along Z, everything stays in one plane, as in a game seen from the side.

```python
self.entity.rigid_body.lock_turn = "xz"
```

## Collision layers

*View > Collision Layers* has a table of which layers touch each other. Every *Physics* component belongs to one. That way, shots can fly through friends, and the player can walk through a door that stops others.

## Joints

A *Joint* connects the body with another one, or with the world.

| Kind | For |
|---|---|
| Hinge | Doors, wheels, flaps |
| Slider | Drawers, lifts |
| Ball | Chains, ropes, lamps that swing |
| Spring | Keeps a distance, softly |
| Fixed | Holds together until it breaks |

- **Limits** say how far it can go, in degrees or metres from the start.
- A **motor** turns or pushes, either with a *speed* or to a *position*. A script changes the position with `entity.joint.goal`.
- With a **force at which it breaks**, `on_joint_break` tells when that happens.

Example: [door on a hinge](../scripting/recipes.md#door-on-a-hinge).

!!! tip "The door swings past its goal?"
    Give the joint more *Damping*. For something that is held at its edge, such as a door, 2 is about right.
