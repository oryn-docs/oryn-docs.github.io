---
description: Creating, finding and removing objects, calling other scripts, and timers.
---

# Creating, finding, timers

## Creating objects

```python
ball = game.spawn("Sphere", (0, 5, 0), scale=0.5, material={"color": (1, 0, 0)})
lamp = game.spawn(name="Lamp", position=(0, 3, 0), light={"color": (1, 0.8, 0.5), "intensity": 8})
copy = game.clone(self.entity)  # with its children, at the same place
enemy = game.place("../prefabs/Guard.prefab", (4, 0, -8))  # a prefab
```

`spawn` takes [components](api/components.md) by their names, each with the values that differ from the defaults. With a shape, the object is a dynamic body unless you give another `rigid_body`, or `None` for no physics.

To make many of something that you have set up in the editor, `clone` one of it, or save it as a [prefab](../guides/building.md#prefabs) and `place` that. Its path is relative to the script. `place` returns the new object, with everything beneath it; later changes of the file don't reach it.

## Changing components

```python
self.entity.light.intensity = 12              # change a value
self.entity.light.set(range=20, shadows=True) # several at once
self.entity.sound = {"file": "../sounds/chime.wav", "start": "code"}  # add
self.entity.rigid_body = None                 # remove
```

A component that the object doesn't have is `None`. So `if other.player:` asks whether it is a player.

## Finding objects

```python
player = game.find("Player 1")             # by its name, or None
lights = [e for e in game.entities if e.light]
enemies = game.tagged("enemy")             # by a tag
parts = self.entity.children
```

Finding in `start` and keeping the result is faster than in every `update`. Better still, use a [value in the Inspector](properties.md#pointing-to-other-objects).

### Tags

A tag says what an object is. Give it some with *Add component > Tags* in the Inspector, or in scripts:

```python
self.entity.add_tag("burning")
if event.other and event.other.has_tag("enemy"):
    ...
nearest = game.tagged("enemy", near=self.entity.position, radius=20)[:1]  # the nearest first
```

An object can have several. The search in the hierarchy finds them, too.

## Removing objects

`entity.destroy()` removes it with everything beneath it. You can keep an entity in a variable after that: it is false in conditions, and using it does nothing.

## Timers

```python
game.after(2, self.explode)              # once, in 2 seconds
tick = game.every(0.5, self.blink)       # again and again
game.cancel(tick)
```

To do several things one after another, a function with [`yield`](time.md) is easier.

Timers follow the time of the game: they stand still in a pause.

!!! warning "Timers go on when their object is gone"
    If an object with a timer may be destroyed, begin the function with `if not self.entity: return`.
