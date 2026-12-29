# Objects and components

A **scene** is a list of objects, called *entities* in scripts. Each has a name, a position, a rotation and a scale. What it *is* depends on its **components**:

| Component | What it adds |
|---|---|
| Mesh, Material | A shape or model that can be seen, and what its surface looks like |
| Light, Particles | [Light, fire, smoke and sparks](../guides/effects.md) |
| Physics, Joint | [Collides, falls, and is connected with others](../guides/physics.md) |
| Terrain | [Ground with hills, grass and trees](../guides/terrain.md) |
| Area | [A piece of a large world, loaded when somebody is near](../guides/large-worlds.md) |
| Player, Camera | [Is controlled by the player; shows the game](../guides/players.md) |
| Navigator | [Walks by itself](../guides/navigation.md) |
| Network | [The same for all players](../guides/multiplayer.md#shared-objects), in projects with multiplayer |
| Animation, Bone | [Plays the clips of a model; follows one of its bones](../guides/animation.md) |
| Sound, Listener | [Plays a sound; hears the game](../guides/sound.md) |
| User Interface | [A part of a menu or display](../guides/menus.md) |
| Scripts | [Your own code](../scripting/index.md) |

*Add component* in the Inspector adds one, the bin beside its name removes it. Any combination works: a lantern is a mesh with a light, a trap is an invisible *Physics* area with a script.

## Children

Drag an object onto another in the Hierarchy to make it a **child**. It then goes along when its parent moves, turns or changes its size. Deleting or duplicating the parent includes its children.

## Directions and units

- Distances are in **metres**, angles in **degrees**, times in **seconds**.
- **Y is up.** Lights and cameras look along **−Z**, models along **+Z**.
