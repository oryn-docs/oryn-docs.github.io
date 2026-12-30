---
description: Moving, fading and waiting within one function, with yield; tasks, and changing values over time.
---

# Things that take a while

A door opens, stays open for a moment, and closes again. With `yield`, that is one function, written in the order in which it happens:

```python title="door.py"
--8<-- "recipes/slow_door.py"
```

The game goes on while a function waits at a `yield`. Any function with `yield` in it works like this, if the engine calls it: `start`, everything that begins with `on_`, and functions for `game.after`, `game.every` and `game.on`. Only `update` and `fixed_update` can't have it, as they are called again and again anyway.

## What to wait for

| | Goes on |
|---|---|
| `yield 1.5` | after 1.5 seconds of the game's time, so not while it is paused |
| `yield` | in the next frame |
| `yield self.entity.move_to(place, 2)` | when it is there |
| `yield lambda: self.lever.has_tag("pulled")` | as soon as the function returns something true |
| `yield self.open()` | when that function, which has `yield` in it as well, is done |

## Changing something bit by bit

```python
lamp.change("light.intensity", 0, seconds=2)            # goes dark
title.change("ui.opacity", 1, 0.5)                      # fades in
gem.change("material.color", (1, 0, 0), ease="linear")
lift.move_to((0, 5, 0), seconds=3)
door.turn_to((0, 90, 0), 1.5)                           # the shortest way
```

`change` works with every number, vector or colour that scripts can set, named as you would write it. It begins at once and goes on by itself: write `yield` in front to wait until it is done, or leave it out to do several things at the same time.

`ease` says how: `"smooth"` begins and ends slowly, `"in"` only begins slowly, `"out"` only ends slowly, and `"linear"` is always as fast.

Another `change` of the same value takes over from where it is. So a door that has to close while it still opens just turns round.

!!! note
    `move_to` goes through whatever is in the way, like setting the position. For somebody who walks around things, use [`go_to`](../guides/navigation.md).

## Beginning and stopping

To begin such a function yourself, give it to `game.run`:

```python
def on_trigger_enter(self, event):
    self.alarm = game.run(self.blink())

def on_trigger_exit(self, event):
    self.alarm.stop()

def blink(self):
    while True:
        yield self.entity.change("light.intensity", 20, 0.2)
        yield self.entity.change("light.intensity", 0, 0.2)
```

`self.blink()` alone does nothing: Python only prepares it. The engine points that out in *View > Game Events*.

`game.run`, `change`, `move_to` and `turn_to` return a task with `done` and `stop()`. It ends by itself when its object is destroyed.

## In saved games

What `change`, `move_to` and `turn_to` are doing goes on after [loading](saving.md). Where a function waits can't be saved: it ends, and that is reported when the game is saved. If it has to go on, begin it again in `on_load`, or use `game.after` with a method.
