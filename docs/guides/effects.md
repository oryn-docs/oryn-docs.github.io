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

**Size** makes shadows natural: sharp where things touch, softer farther away. For lamps it is in metres, 0.1 for a bulb; for the sun in degrees, 0.5 for the real one and 5 for a hazy day. 0 is equally soft everywhere, and quicker.

*Glow* of a material makes the surface bright, but doesn't light anything around it. Add a light for that.

**A lamp that looks right** is a *Point* light with *Shadows* where its bulb is, a bulb with *Glow*, and a shade that lets the light out: turn off *Casts shadows* in the *Mesh* section of glass and cloth. Leave it on for a shade of metal, which only lets light out below. Without that, the lamp stands in its own shadow. In a script, it is `entity.mesh.shadows = False`.

48 views can have shadows at a time: a point light takes 6, a spot 1. The lights that look largest get them, and the others shine through walls, so give lamps a small *Range* and don't light every room at once.

## Fog and beams of light

![Sunlight falls through windows into a hazy room, and a lamp shines down on a robot](../img/beams.webp){ width="1234" height="676" }

Under *Environment*:

| | |
|---|---|
| Fog | How dense it is. 0.02 to 0.05 is haze, 0.2 is thick |
| Fog color | What you see where no light falls into it. Dark colours let beams stand out |
| Light in fog | Beams of the sun and the glow around lamps, with the shadows in them |
| Fog height | Over how many metres it gets thinner towards the top. 1 or 2 is mist on the ground |

For beams through a window, you need a room, the sun outside, both with shadows, and little *Ambient* light. A *Spot* light in fog is a street lamp or a torch.

Scripts can change all of this while playing with `game.environment`, see [Day and night](sky.md#in-scripts).

## A sky by the time of day

*Environment > Day and night* draws a sky with sun, clouds, stars and moon, which lights the scene. See [Day and night](sky.md).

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

They are moved by the graphics card, so tens of thousands are no problem. Smoke fades out softly where it meets the ground.

### Bouncing, snow and rain

*When they hit* says what happens to particles at a floor, a wall, a landscape or a character:

![Sparks bounce down a ramp, snow stays on a ball and the floor](../img/particles-hit.webp){ width="1000" height="430" }

| | For |
|---|---|
| Nothing | Fire and smoke. They go through everything |
| Bounce | Sparks, which start with it. *Bounciness* is how much of their speed they keep |
| Stay | Snow, ash and leaves. They lie there until their *Lifetime* is over |
| Disappear | Rain |

For snow over a small place, start with *Sparks*: a wide *Area* high above, *Speed* 0.2, *Spread* 360°, *Gravity* 0.12, *Stretch* 0, *Lifetime* 7, white without *Shines*, and *Stay*.

!!! note
    Particles only hit what is in the picture. If the camera looks away, those that fall meanwhile go through the floor.
