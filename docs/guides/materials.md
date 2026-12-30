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
