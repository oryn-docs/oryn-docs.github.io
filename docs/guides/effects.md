# Light and particles

## Light

A new scene has a *Sun*. Its rotation decides where the light comes from: turn it like any other object. Without any light, the scene is dark.

| Light | |
|---|---|
| Point | In all directions, such as a lamp |
| Spot | A cone, such as a torch |
| Directional | The same everywhere, such as the sun |

All of them can throw shadows. *Range* is how far a light reaches: keep it as small as possible, because that is faster. The brightness of the sky, the background, *Exposure* and *Fog* are under *Environment*.

*Glow* of a material makes the surface bright, but doesn't light anything around it. Add a light for that.

## Particles

*Particles* adds fire (with a light), smoke or sparks. The effect only sets the values below it, so you can make rain, snow, dust or an explosion by changing them.

- *Per second* is how many appear, *Burst* how many at once.
- They leave along the +Y axis of the object, within the angle *Spread*. Negative gravity lets them rise.
- *Shines* suits fire and magic, otherwise they cover what is behind, like smoke.

```python
self.entity.particles.active = False   # those that are there live on
self.entity.burst(50)                  # so many at once, also right before destroy()
```

They are moved by the graphics card, so tens of thousands are no problem. They don't bounce off things yet.
