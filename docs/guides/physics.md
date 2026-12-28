# Physics and joints

Add *Physics* to let an object take part in collisions. It has the shape of its mesh; without a mesh, it is an invisible box of its scale.

| Body | |
|---|---|
| **Static** | Stays where it is: walls, floors. Scripts can still move it, such as a lift |
| **Dynamic** | Falls, rolls, and can be pushed. *Mass*, *Friction* and *Bounce* decide how |
| **Trigger** | An area that stops nothing and reports [what enters and leaves](../scripting/events.md) |

Bodies beneath a dynamic one in the hierarchy become a part of it, so a table can be made of five boxes. Gravity is under *Environment*.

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
