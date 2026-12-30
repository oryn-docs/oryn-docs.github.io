---
description: "Cameras that draw into a picture: security screens, minimaps and views without perspective, in the editor and from scripts."
---

# Screens and maps

A camera can draw what it sees into a picture instead of showing the game. The picture then goes wherever a texture does: onto a screen in the world, or into a menu as a map.

![A screen on a wall shows another view of the scene, and a map of it is in the corner](../img/screens.webp){ width="1920" height="1080" }

## A screen

1. Add a *Fixed* camera, and turn it to what the screen should show.
2. In the Inspector, give it a name under **Picture**, such as `hall`.
3. Add a cube, make it flat, and choose *What the camera "hall" sees* as its **Glow map**. A black *Color* and a *Glow* of 1 make it a screen that shines by itself.

As *Color map*, the picture is lit like a poster instead.

## A minimap

1. Add a camera that *follows the player*. Under *Offset*, enter 0, 40, 0: straight above.
2. Turn off **Perspective**. **Height** is how many metres the map shows.
3. Name its **Picture** `map`.
4. Add a *Picture* from *Add > UI*, put it into a corner, and choose *What the camera "map" sees*.

The map moves along with the player, north (−Z) stays at the top, and it needs no script.

## Settings

| | |
|---|---|
| **Picture** | Its name. In files and scripts, use `camera:` and the name in the place of an image file |
| **Size** | Width and height in pixels. Give it the shape of the screen, otherwise it is stretched |
| **Drawn** | How many times a second. 0 is in each frame |

The camera no longer shows the game by itself, but `game.view_camera` can still switch to it.

!!! tip "Fast enough"
    Each picture draws the scene once more. Small ones, drawn 10 to 20 times a second, cost much less, and an old security camera looks right that way. Nothing is drawn while the screen is out of view. *View > Performance* shows what the pictures cost.

## From a script

Shows two cameras in turn, five seconds each, like the screen of a guard:

```python
from oryn import Script, game

PICTURES = ["camera:hall", "camera:yard"]

class Screen(Script):
    def start(self):
        self.shown = 0
        game.every(5, self.next)

    def next(self):
        self.shown = (self.shown + 1) % len(PICTURES)
        self.entity.material.emissive_map = PICTURES[self.shown]
```

Zooming the map is a single property: `game.find("Map camera").camera.orthographic = 80`.

## What is not in the picture

Menus, dark corners (ambient occlusion) and grass far away from the player. At most eight pictures are drawn at once. For a mirror, there is a [setting of the material](mirrors.md).
