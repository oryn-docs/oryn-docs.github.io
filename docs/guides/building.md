---
description: "Building levels: stairs, walls with doors, prefabs, copies in rows, putting things down, locking them, and checking the scene for mistakes."
---

# Building levels

## Building blocks

*Add > Building Block* has shapes that you adjust in the Inspector instead of putting them together from cubes.

![The five building blocks](../img/building-blocks.webp){ width="1600" height="900" }

| | |
|---|---|
| **Stairs** | Width, height, length and number of steps. A player climbs steps of up to 0.35 m, unless you change it |
| **Ramp** | A slope of any length and height |
| **Arch** | A wall with a round passage |
| **Wall** | With as many doors and windows as you like: where they begin, how wide and how high |
| **Outline** | Draw the ground plan as a list of corners; it is pulled up to a height |

They collide exactly as they look, so one can walk up the stairs and through the door. They stand still; under *Physics* you can change that.

## Prefabs

A prefab is an object with everything beneath it, saved as a file: a house, a lamp, an enemy with its script. Place it as often as you like. When the file changes, all copies follow, in all scenes.

1. Right-click an object in the hierarchy and choose **Make prefab**. The file is in `assets/prefabs`.
2. Drag it from the *Assets* panel, which shows a picture of it, into the scene, or double-click it.
3. Change one copy, and choose in the Inspector:

| | |
|---|---|
| **Apply** | Puts the change into the file, so all copies get it |
| **Revert** | Makes this copy like the file again |
| **Unlink** | Makes ordinary objects of it, which no longer follow the file |

What you change about a copy without applying it stays: a red lamp stays red when the others become brighter. Name, place and rotation always belong to the copy.

Scripts place them, too. The path is relative to the script:

```python
enemy = game.place("../prefabs/Guard.prefab", (4, 0, -8), rotation=(0, 90, 0))
```

## Many at once

*Edit > Duplicate Many* makes a row or a grid of copies. With a distance of 0, they stand side by side: good for fences and tiles.

++end++ lets the selected object down onto whatever is below it.

## Locking

Right-click an object and choose **Lock**. It then can't be selected in the viewport, moved or deleted by accident, with everything beneath it. [Agents](agents.md) can't change it either. The padlock in the Inspector unlocks it.

## Hiding

++h++ hides the selected objects, such as the roof of a house while you furnish it. They are only gone in the editor: the game, and pictures from its cameras, show them. *Edit > Show Everything* brings them all back.

## Checking the scene

*View > Check Scene* finds what is easy to overlook: missing files, bodies inside of each other, things that hang in the air, places that nobody can walk to, buttons that cover each other, a scene without light, and scripts with errors. Click a line to go there.
