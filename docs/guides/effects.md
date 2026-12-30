---
description: Lights, the sky, glow, fire, smoke and sparks.
---

# Light and particles

## Light

A new scene has a *Sun*. Its rotation decides where the light comes from: turn it like any other object. Without any light, the scene is dark.

| Light | |
|---|---|
| Point | In all directions, such as a lamp |
| Spot | A cone, such as a torch |
| Directional | The same everywhere, such as the sun |

All of them can throw shadows. *Range* is how far a light reaches: keep it as small as possible, because that is faster. The brightness of the sky, the background, *Exposure* and *Fog* are under *Environment*.

The sun throws shadows up to *Shadow range* under *Environment*, sharper near the camera than far away.

*Glow* of a material makes the surface bright, but doesn't light anything around it. Add a light for that.

## A picture as the sky

Under *Environment > Sky picture*, choose a picture of all directions, twice as wide as high. It is seen behind everything, lights the scene from all sides, and metals reflect it. `.hdr` files are best, because they know how bright the sky really is; there are many free ones on the internet. An ordinary picture works, too.

- *Turned* brings the sun in the picture to where the *Sun* of your scene is. Only the *Sun* throws shadows.
- The picture lights the scene even without any light. For a night, use a dark picture or a low *Brightness*.

![Balls of metal that reflect an evening sky, and the settings under Environment](../img/sky.webp){ width="1328" height="798" }

## The whole picture

Under *Environment > Picture*:

| | |
|---|---|
| Bright light | How light that is brighter than the screen is shown: *Neutral* keeps colours, *Filmic* has more contrast, *Cut off* does nothing |
| Contrast, Colors | Of everything; colours at 0 are black and white |
| Glow | Around what is very bright, such as flames |
| Dark corners | Less light where things touch, and in corners |
| Reflections | Smooth surfaces show what is around them. For mirrors and shiny floors, see [Mirrors, glass and water](mirrors.md) |

New scenes start with a little glow, dark corners and reflections. Older ones look as before until you change this.

## Particles

*Particles* adds fire (with a light), smoke or sparks. The effect only sets the values below it, so you can make rain, snow, dust or an explosion by changing them.

- *Per second* is how many appear, *Burst* how many at once.
- They leave along the +Y axis of the object, within the angle *Spread*. Negative gravity lets them rise.
- *Shines* suits fire and magic, otherwise they cover what is behind, like smoke.

```python
self.entity.particles.active = False   # those that are there live on
self.entity.burst(50)                  # so many at once, also right before destroy()
```

They are moved by the graphics card, so tens of thousands are no problem. Smoke fades out softly where it meets the ground. They don't bounce off things yet.
