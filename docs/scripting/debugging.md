---
description: Printing, error messages, and trying out changes while the game runs.
---

# Finding mistakes

## Errors

A mistake stops only the script that made it; the game goes on. The message is shown in the status bar, in the Inspector and in *View > Game Events*, with the file, the line and the function:

![A script with an error: hunt.py, line 31, in show: 'Hunt' object has no attribute 'score'](../img/script-error.webp){ width="340" height="596" }

Correct it and save the file: the script starts to run again, also while playing.

## Looking inside

`print()` writes to *Game Events*:

```python
print("Speed", self.entity.velocity.length)
```

Not in every frame, or you won't find anything. `if input.pressed("Jump"): print(...)` helps, or a timer.

Pause the game in the menu bar and select an object to see its current values in the Inspector. You can also set `game.time_scale = 0.2` for a while to see it in slow motion.

## Common mistakes

| What you see | Often the reason |
|---|---|
| `on_trigger_enter` is never called | *Body* isn't *Trigger*, or neither of the two has physics |
| It happens for everything, not only the player | Check `event.other and event.other.player` |
| `'NoneType' object has no attribute …` | Nothing is chosen in the Inspector, `game.find` found nothing, or the object lacks that component |
| Something is faster on another computer | `* dt` is missing |
| All objects share a list | It was made in the class instead of in `start` |
| The object falls although a script moves it | Its *Body* is *Dynamic*. Use *Static* for lifts and doors |
| The game stands still, then a script has an error | It waits or never ends its loop. After 3 seconds the engine stops it |
| A key does nothing | The action isn't in *Input Mapping*, or is written differently |
