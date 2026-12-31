---
description: "Mirrors, polished floors, glass and water: the material settings behind them, in the editor and from scripts."
---

# Mirrors, glass and water

A material can reflect the scene, let you see through it, or both.

![A mirror and a polished floor, a glass ball, a block of green glass, and a pool of water](../img/mirrors.webp){ width="1920" height="1080" }

*Add > Water* and *Add > Mirror* give you a finished one. What they do is in the *Material* section of the Inspector, and works on other objects too.

## A mirror

Turn on **Mirror** for something flat: a wall, a pane, a floor, a plane.

| | Metallic | Roughness | Color |
|---|---|---|---|
| Mirror | 1 | 0 | nearly white |
| Polished floor | 0 | 0.1 to 0.3 | that of the stone |
| Brushed metal | 1 | 0.3 to 0.5 | that of the metal |

!!! warning "Use it for a few things"
    The scene is drawn once more for each mirror. Only the largest ones in view get that, one to four of them by the picture quality, and the others reflect the sky. Several objects in the same plane, such as the tiles of a floor, count as one.

## Everything else that shines

Balls, cars and other things that are not flat reflect what is around them with **Reflections** in the *Environment* panel. It is on in new scenes. The smoother and the more metallic a surface is, the more you see; from a *Roughness* of 0.6, there is nothing.

It is quick, but only knows what is in the picture. What is outside of it, or on the side that you don't see, is replaced by the [sky](effects.md). For a wall mirror or a floor that matters, turn on *Mirror*.

## Glass

| | |
|---|---|
| **Opacity** | How much the surface covers. 0.05 to 0.2 for glass. *Color* tints what is behind |
| **Refraction** | How much what is behind it is bent: 1.5 for glass, 1 for not at all |
| **Roughness** | 0.05 for clear glass, 0.3 to 0.6 for frosted glass |

A window pane should be a thin cube.

## Water

| | |
|---|---|
| **Clarity** | How many metres deep you can see. What is deeper takes on the *Color* |
| **Waves** | 0 is a puddle, 0.3 a lake, 1 rough water. They run with the wind of the *Environment* |
| **Mirror** | On for calm water. A large lake in the distance looks fine without |

Water is only a surface: nothing swims in it by itself. An area of type *Trigger* below it tells a script what has fallen in.

## From a script

A window that frosts over while somebody stands in front of it:

```python
from oryn import Script

class Window(Script):
    def start(self):
        self.goal = 0.05

    def on_trigger_enter(self, event):
        self.goal = 0.5

    def on_trigger_exit(self, event):
        self.goal = 0.05

    def update(self, dt):
        material = self.entity.material
        material.roughness += (self.goal - material.roughness) * min(dt * 3, 1)
```

The names are `mirror`, `opacity`, `refraction`, `clarity` and `waves`.

A mirror is also drawn while a wall is in front of it. In a house, let each one work only while a player with the tag `player` is near:

```python
from oryn import Script, game

class Mirror(Script):
    near = 4.5  # metres

    def start(self):
        game.every(0.2, self.look)

    def look(self):
        self.entity.material.mirror = bool(game.tagged("player", self.entity.position, self.near))
```

## What to know

- A mirror seen in another mirror, or on the [screen of a camera](screens.md), only reflects the sky.
- Glass and water cast no shadow.
- Imported models keep their own materials. Choose *Custom* to make one clear.
