---
description: "A sky with sun, clouds, stars and moon by the time of day, for levels that stand still or go through a whole day, in the editor and from scripts."
---

# Day and night

Oryn can draw the sky by itself: blue at noon, red in the evening, with clouds that move with the wind, stars and a moon. You need no picture for it.

![The same place in the morning, at noon with clouds, in the evening and at night](../img/daynight.webp){ width="1600" height="898" }

Turn on *Environment > Sky > Day and night*:

| | |
|---|---|
| Time | Hours. The sun rises at 6, is highest at 12 and sets at 18 |
| Clouds | From none to a grey sky, which also dims the sun |
| Day lasts | How many minutes 24 hours take while the game runs. *Time stands still* if it is 0 |
| Turned | Where the sun rises. Without it, that is along the red axis (X) |

The sky lights the scene and is reflected. It also moves and colours the light of your *Sun*: white at noon, red when it is low, and weak and blue at night, when it is the light of the moon. You still set its *Intensity* and shadows in the section *Sun*; 2 to 3 looks sunny. Its direction comes from the time.

- If the nights are too dark to play, raise *Ambient*, or add lamps.
- [Fog](effects.md#fog-and-beams-of-light) gets darker at night with the sky.
- *Wind* moves the clouds, and grass and trees with them.

A [picture as the sky](effects.md#a-picture-as-the-sky) is not used while this is on.

## In scripts

`game.environment` has everything that is under *Environment*, by the same names:

```python
from oryn import Script, game

class Weather(Script):
    def start(self):
        sky = game.environment
        sky.day_night = True
        sky.time = 6.5           # early in the morning
        sky.day_length = 10      # a day takes ten minutes
        game.every(60, self.rain)

    def rain(self):
        game.environment.clouds = 1
        game.environment.fog = 0.02
        game.after(20, self.clear)

    def clear(self):
        game.environment.clouds = 0.3
        game.environment.fog = 0
```

Lamps that go on in the evening:

```python
from oryn import Script, game

class StreetLamp(Script):
    def update(self, dt):
        night = game.environment.time > 18 or game.environment.time < 6
        self.entity.light.intensity = 8 if night else 0
```

Changes last until the game ends or another scene is loaded. All names are [in the reference](../scripting/api/game.md#environment).

## Playing together

The server decides about the time, the weather and the rest of the environment, and everybody sees the same. So change them on the server only. A picture of the sky is the exception: each computer keeps its own.
