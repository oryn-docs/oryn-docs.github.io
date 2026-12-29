---
description: "Landscapes: hills, materials painted on the ground, grass and trees, and changing the ground from a script."
---

# Landscapes

*Add > Terrain* puts ground around you that you can shape: flat at first, and 255 m long. Everything else stands on it, walks over it and rolls down its hills.

![A landscape with a path, grass, trees and rocks, and the brushes in the Inspector](../img/terrain.webp){ width="1600" height="900" }

## Shape and paint

Select the terrain and choose a brush in the Inspector. Then hold the left mouse button in the view.

| Brush | |
|---|---|
| **Raise** | Makes hills; with ++shift++ valleys |
| **Smooth** | Evens out what is rough |
| **Flatten** | Makes the ground as high as where you began: for houses and roads |
| **Roughen** | Adds bumps |
| **Paint** | Covers the ground with the material that you choose below |

++ctrl++ and the mouse wheel change the size of the brush, ++esc++ puts it away, and ++ctrl+z++ takes back a whole stroke.

A new terrain has *Grass*, *Rock*, *Earth* and *Sand*. Under *Materials* you change their colours, give them textures, and add more, up to eight.

## All of it at once

- **Make a landscape** gives you hills or mountains. Another *Seed* gives another landscape. *Flat middle* leaves room to build on.
- **Heights from a picture** takes a greyscale picture: black is low, white is high. Pictures with 16 bits (`.png`, `.r16`, `.raw`) have no steps.
- **Cover by slope and height** paints by rule: rock where it is steeper than 32°, or snow above 100 m. With *Patches*, it covers only some places.
- **Size** makes the terrain larger or finer. What is around the middle stays.

A good order is: landscape, cover, then the brushes for paths and places.

## Grass and trees

**Add plants** has grass, trees, conifers, bushes and rocks, and *Own model* for your own files. You don't place them one by one: they grow by themselves on the material under *Grows on*. Paint a path with *Earth*, and the grass on it is gone.

| | |
|---|---|
| **Amount** | So many on 100 m² |
| **Patches** | Below 1, they grow only in some places, such as in woods with clearings |
| **Steepest** | They don't grow on steeper ground |
| **Solid** | The radius that nobody can walk through, such as a trunk. *No* for grass |
| **Seen up to** | Farther away they are not drawn. Less is faster |

They move in the wind, which you set under *Environment > Wind*.

!!! note
    Trees and other plants have no names, and scripts can't find them. For a tree that can be cut down, place an object.

## From a script

The ground can change during the game:

```python
land = game.find("Terrain")
land.shape_ground("raise", at=self.position, radius=3, strength=-1)   # a crater, 1 m deep
land.shape_ground("paint", at=self.position, radius=3, layer="Earth")
```

`land.ground_height(point)` tells how high the ground is there, and `land.ground_layer(point)` what it is made of, such as for the sound of footsteps. All of it is under [Entity](../scripting/api/entity.md).

- After the game, the ground is as before. [Saved games](../scripting/saving.md) remember it.
- In a [multiplayer game](multiplayer.md), give the terrain a *Network* component and change it on the server: then everybody sees it, also those who join later.

## Good to know

- The ground is in a file of its own beside the scene, such as `Level.terrain` for `Level.scene`. Keep both together.
- A landscape has no caves or overhangs. Put models there.
- A scene with a terrain has no invisible floor: who walks over the edge falls.
