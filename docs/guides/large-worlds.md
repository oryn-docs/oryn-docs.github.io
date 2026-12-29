---
description: "Large worlds: areas that a game loads when somebody comes near, and frees again behind them."
---

# Large worlds

A town with thousands of objects doesn't have to be in memory all at once. Put its parts into **areas**: the game loads those that are near, and frees them when everybody has left.

## Split a scene

*Edit > Split into Areas…* does it for the whole scene:

1. **Square** is the size of each piece. 100 m is a good start.
2. **Loaded within** is how near somebody has to be: the camera, or a player.
3. **Large things** get areas of their own that are **seen up to** a greater distance. From afar, a town then has its houses, but not yet the chairs in them.
4. **Split** makes the areas. ++ctrl+z++ takes it back.

In the hierarchy, each area is an object with its things beneath it. Players, cameras, the sun, terrains, menus and shared objects stay as they are.

You can make areas yourself, too: *Add component > Area* on any object, then drag others onto it. That fits a cave, an island or the inside of a house. Areas can be in areas: a small distance for the furniture in a house, and a large one for the house.

!!! note
    The editor always shows everything, so that you can work on it. Areas only come and go while the game runs.

## What happens in the game

- Files are read in the background, so the picture doesn't stop. Whoever is suddenly right there, such as after teleporting, gets the area at once.
- Things come back where they were. Moving ones go on at the same speed.
- Scripts in an area pause while it is away. Afterwards they go on, with the same values.
- An area in which a player is always stays. So does one with a ball or a walking character that is still near.
- In a [multiplayer game](multiplayer.md), areas with shared objects are always there.
- [Saved games](../scripting/saving.md) contain everything, near or far.
- Textures of things that are far away are kept in a smaller size, without anything to set.

What is loaded appears all at once. Choose a distance at which it is hidden behind something, or set *Environment > Fog* so that it comes out of the mist.

## From a script

`game.find` only finds what is there. Ask the area first:

```python
from oryn import Script, game

class Bell(Script):
    def on_trigger_enter(self, event):
        village = game.find("Village")
        if village.area_loaded:
            game.find("Church bell").play_sound()
```

!!! tip
    Keep what the whole game needs outside of areas: the score, doors that are opened from afar, and scripts that must never pause.

## Good to know

- *Check Scene* tells you when a script refers to something in an area, because it may be away.
- The ground of a [landscape](terrain.md) isn't in pieces, only what stands on it.
