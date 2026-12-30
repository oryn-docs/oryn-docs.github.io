---
description: The panels, moving through the scene, and the most important keys.
---

# The editor

![The editor with a level](../img/level.webp){ width="1600" height="900" }

| Part | What it is for |
|---|---|
| **Hierarchy** (left) | Adds objects, and lists all objects of the scene. Drag one onto another to make it a child |
| **Viewport** (middle) | The scene. Click an object to select it, drag the arrows to move it |
| **Inspector** (right) | Everything about the selected object. *Environment* beside it has the sky, fog, glow and gravity |
| **Assets** (below) | Models, textures, sounds and scripts of the project. Drag them into the scene, or onto an object. *View > Assets* shows it |
| **Play, pause, stop** (above) | Tries the game out in the viewport. After stopping, the scene is as it was before |

## Moving around

| Input | |
|---|---|
| Hold the right mouse button | **Fly**: the mouse looks around, ++w++ ++a++ ++s++ ++d++ move, ++e++ and ++q++ go up and down |
| … with ++shift++ | Four times faster |
| … and turn the wheel | Changes the speed. It is remembered for each project |
| ++alt++ and drag with the left button | Circle around the middle of the view |
| Drag with the middle button | Move sideways |
| Wheel | Closer or farther |
| ++f++ | Go to the selected object |

## Changing things

| Input | |
|---|---|
| ++w++ / ++e++ / ++r++ | Arrows to move, rings to turn, handles to scale |
| ++l++ | Along the axes of the world or of the object |
| Hold ++ctrl++ while dragging | Snap to steps |
| ++ctrl++ or ++shift++ and click | Select several objects |
| Drag over the view with the left button | Select all that is completely within the box |
| ++ctrl+c++ / ++ctrl+x++ / ++ctrl+v++ | Copy, cut and paste, also into another scene |
| ++ctrl+d++ / ++del++ | Duplicate / delete, with everything beneath it |
| ++ctrl+g++ | Group: puts what is selected beneath a new object |
| ++h++ | Hide or show, only in the editor |
| ++end++ | Let the object down onto what is below it |
| ++ctrl+z++ / ++ctrl+y++ | Undo / redo, up to 100 steps |
| ++ctrl+a++ / ++esc++ | Select everything / nothing |
| ++ctrl+s++ | Save the scene |
| ++ctrl+p++ | Play or stop |

*Edit > Duplicate Many* makes rows and grids. Right-click an object in the hierarchy to **lock** it, so that it isn't moved by accident, or to make a [prefab](../guides/building.md#prefabs) of it.

## Several objects at once

![Three objects are selected; the Inspector changes all of them](../img/several.webp){ width="1600" height="900" }

What you do to one of them is done to all: move, turn and scale them with the arrows, or change a value in the Inspector. Only that value becomes the same; everything else about them stays different.

In the hierarchy, ++shift++ and a click selects everything in between, and dragging one row moves all that are selected.

**Search** above the hierarchy finds objects by name, by what they are, such as `light` or `sound`, or by their script. ++enter++ selects all that were found. So `light`, ++enter++, and a new *Intensity* changes all lights of a level.

## Lining up

While you drag something along an arrow, it stops where its sides or its middle are level with those of another object. Lines show with which one. The button beside *Snap* turns that off.

## Going back

*Edit > Undo List* shows what each of the last 100 steps has done, and marks those of an [agent](../guides/agents.md). Click one to go back to how the scene was after it, and forth again.

## More windows

![The View menu](../img/view-menu.webp){ width="167" height="629" }

- *Check Scene* finds [mistakes that are easy to overlook](../guides/building.md#checking-the-scene).
- *Game Tests* [plays the game by itself](../guides/testing.md) and says what doesn't work.
- *Game Events* lists what happens in the running game, and what scripts `print`.
- *Input Mapping* sets [which keys do what](../scripting/input.md).
- *Animation*, *Sound Mixer*, *Collision Layers* and *Saved Games* belong to their [guides](../guides/index.md).
- *Game Settings* decides [what players can change](../guides/settings.md).
- *Languages* has [what the texts are called](../guides/languages.md) in other languages.
- *Collision Shapes* shows [what bodies really collide as](../guides/physics.md#shapes).
- *Walkable Ground* shows where [characters can walk by themselves](../guides/navigation.md).
- *Performance* shows where the time of each frame goes.

## If the editor crashes

Unsaved changes are kept every few seconds. At the next start, the editor offers to recover them; the file of your scene stays as it is until you save.

![The editor offers to recover unsaved changes](../img/recover.webp){ width="456" height="212" }

*View > Error Log* shows what went wrong.
