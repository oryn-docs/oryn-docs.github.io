---
description: "Decals: dirt, signs, cracks and road markings on surfaces that are there already, also from a script, such as bullet holes."
---

# Decals

A decal is a picture on whatever is there already: mud on the ground, a sign on a wall, a crack, stripes on a road. It bends around edges and follows the hills of a [landscape](terrain.md).

![A sign, mud and stripes as decals on a wall, the ground and a crate](../img/decals.webp){ width="1920" height="1080" }

## Put one somewhere

Hold ++ctrl++ and drag a picture from the *Assets* panel to its place. Without ++ctrl++, the picture becomes the texture of the whole object.

Or use *Add > Decal*, which puts one in the middle of the view. Then choose its *Color map* under *Material*. What is see-through in the picture stays as it is, so a `.png` with transparency is best.

Its *Material* works like [any other](materials.md): a normal map gives it depth, a low *Roughness* makes a puddle, *Glow* lets it shine, and as a file, many share it.

## Settings

The orange box shows where the decal is: it covers the surfaces in it. Its **Scale** is the width, height and depth of the box. If a part of the picture is missing on uneven ground, make it deeper.

| | |
|---|---|
| **Opacity** | How much one sees of it |
| **Angle** | Surfaces that are turned away further stay clean, such as the sides of a step with mud on it |
| **Seen up to** | It fades out at this distance. Good for small ones |
| **Order** | Higher ones cover lower ones |
| **Moving things** | Also covers players and whatever else moves through the box |

## On things that move

Decals only cover what stands still, so nobody walks through the mud and has it on their face. Dropped onto something that moves, such as a crate, the decal is attached to it. It then moves along, and covers only that. In the hierarchy, you can drag a decal onto an object yourself.

A picture on a character slides a little over the skin when it moves.

## From a script

A hole where something was hit. `look_at` turns the decal away from the surface:

```python
from oryn import Script, game, input

class Gun(Script):
    def update(self, dt):
        if not input.pressed("Fire"):
            return
        hit = game.raycast(self.entity.position, self.entity.forward, ignored=self.entity)
        if hit is None:
            return
        hole = game.spawn(position=hit.point, scale=(0.2, 0.2, 0.1), decal={"distance": 30}, material={"color_map": "../textures/hole.png"})
        hole.look_at(hit.point + hit.normal, model=True)
        hole.parent = hit.entity         # moves along with what was hit
        game.after(20, hole.destroy)
```

!!! note
    Up to 1024 decals are drawn at once, the largest ones if there are more. Remove old ones after a while.

They are not on glass and other transparent surfaces, nor on grass.
