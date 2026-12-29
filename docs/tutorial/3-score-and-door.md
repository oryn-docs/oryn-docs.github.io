---
description: Counting gems, a text on the screen, and a door that opens.
---

# 3. Score and door

The gems disappear, but nobody counts them. For the rules of the game, there will be one object that knows everything.

## The door

Select `Door` and add a new script `door`:

```python title="door.py"
--8<-- "gem_hunt/door.py"
```

`open()` is not a function that the engine knows. It is yours, and other scripts will call it. `towards` goes closer to a place by a certain distance, but never past it.

## The score on the screen

*Add > User Interface > Text* puts a text over the picture. Name it `Score`, choose the upper left square under *Place*, set *Offset* to 40, 30 and make it larger.

## The way out

*Add > Empty* makes an object without anything. Name it `Finish`, put it at 0, 1, −13 and set its *Scale* to 3, 2, 2. Add:

- *Physics* with *Body* **Trigger**: an invisible area behind the door
- *Particles* with the effect *Sparks*, so that players see where to go

## The rules

Add another *Empty*, name it `Game`, and give it a new script `hunt`:

```python title="hunt.py"
--8<-- "gem_hunt/hunt.py"
```

Save it, then look at the Inspector: `display`, `door` and `finish` have become lists of the objects in the scene. Choose *Score*, *Door* and *Finish*.

![The Inspector shows the values Goal, Display, Door and Finish of hunt.py](../img/script-values.webp){ width="340" height="596" }

Two new things:

- `Entity | None = None` makes a value that **points to another object**.
- `game.on(...)` **listens to an event of another object**. `on_trigger_enter` would only tell about the entity that the script belongs to.

## The gems report

Now the gems can tell `Hunt` that they were collected. Change `gem.py`:

```python title="gem.py" hl_lines="7 16"
--8<-- "gem_hunt/gem.py"
```

`get_script("Hunt")` returns the running script of that class, so you can call its functions and read its values.

Play: the score counts up, and with the fifth gem the door slides open.

![All five gems are collected, and the door is open](../img/door-open.webp){ width="987" height="587" }

[Next: a guard](4-guard.md){ .md-button .md-button--primary }
