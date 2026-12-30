---
description: "Materials: colour, roughness, metal and glow, textures, and material files that many objects share."
---

# Materials

What a surface looks like is under *Material* in the Inspector.

![Objects that share a material, with its file in the Inspector and in the Assets panel](../img/materials.webp){ width="1920" height="1080" }

| | |
|---|---|
| **Color** | Of the whole surface. It is multiplied with the *Color map* |
| **Roughness** | 0 is like a mirror, 1 is matt |
| **Metallic** | 0 for wood, stone and plastic, 1 for metal |
| **Mirror**, **Opacity**, **Refraction**, **Clarity**, **Waves** | For [mirrors, glass and water](mirrors.md) |
| **Glow** | How bright it shines by itself. It [doesn't light](effects.md) anything around it |

Models bring their own materials. Choose *Custom* to give them another one.

## Textures

Drag a picture from the *Assets* panel onto an object, or onto one of the fields:

| | |
|---|---|
| **Color map** | The picture that you see |
| **Normal map** | Small bumps, such as the joints between bricks |
| **Metal/rough** | Green says how rough it is, blue whether it is metal |
| **Occlusion** | Dark where little light gets into cracks |
| **Glow map** | Which places glow, and in which colour: lit windows, or the lamps of a machine |

With ++ctrl++ held, the picture becomes a [decal](decals.md) at that place instead.

Dropped onto an object, a file finds its field by its name: `wall_normal.png`, `wall_ao.png` or `wall_emissive.png`. **Tiling** repeats them all.

## Patterns without a texture

*Pattern* puts dirt, rust or snow on top of a material, also on that of a model. You need no picture for it, and it is never blurred or repeated:

![Balls with dirt, rust, worn paint, snow, moss, marble and terrazzo](../img/patterns.webp){ width="1000" height="210" }

Choose one under *Start with* and change it from there:

| | |
|---|---|
| **Pattern** | *Patches* for dirt, rust and snow, *Veins* for marble, *Specks* for terrazzo and pebbles |
| **Amount** | How much of the surface it covers |
| **Size**, **Sharpness** | How large it is, and whether its edges are like clouds or like torn paper |
| **Height** | How far it seems to stand out. Negative for paint that has come off |
| **Upward** | 1: only where the surface faces up, like snow and moss |

Each object looks a little different, so ten crates with one material don't look like copies. For large floors and walls, try *Large and soft*.

This lets something rust while the game runs:

```python
from oryn import Script, game

class Rusts(Script):
    def update(self, dt):
        material = self.entity.material
        material.pattern_amount = min(material.pattern_amount + 0.05 * dt, 0.8)
```

## Skin, wax and leaves

Hold a hand in front of a lamp, and it glows red. *Light passes through* does that:

![A candle, a ball of jade, a leaf and a figure with light behind them](../img/light-through.webp){ width="1000" height="440" }

- *Strength* is about 0.5 for skin, and 0.8 for wax, jade and leaves.
- *Its color* is that of the light which comes through: red for skin, else about that of the thing itself.
- *Depth* is how far the light gets: 0.02 m for skin, 0.05 to 0.2 m for wax.

It is best seen with a light behind the object that has *Shadows*. They tell how thick it is at each place.

## One material for many objects

At first, every object has a material of its own. As a file, many can share it:

1. Click **File** in the *Material* section and choose **Save as a new material**. The file is in `assets/materials`.
2. Drag it from the *Assets* panel onto other objects, or choose it under **File** there.
3. Change something about one of them. All others change with it, in all scenes.

!!! warning
    Changes go into the file at once, not only when you save the scene. ++ctrl+z++ takes them back there, too.

**Only this object** under *File* gives an object its own copy again, and what you change about it then stays with it. [Prefabs](building.md#prefabs) can use material files as well.

## From a script

A script can give its object another file. The path is relative to the script. Other values that it sets are only about this object, and neither change the file nor the others:

```python
from oryn import Script

class Lamp(Script):
    def on_trigger_enter(self, event):
        self.entity.material.file = "../materials/lamp on.material"
        self.entity.material.emissive = 3
```
