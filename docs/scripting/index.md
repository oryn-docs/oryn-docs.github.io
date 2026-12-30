---
description: How scripts work, how to make one, and the rules to remember.
---

# Scripting

Games are written in **Python**. You don't have to install it; the engine brings Python 3.14 along.

A script is a `.py` file with one class that derives from `Script`:

```python title="spinner.py"
--8<-- "recipes/spinner.py"
```

Objects run it by their *Scripts* component. One file can be used by many objects, and each gets an object of the class of its own. One object can have several scripts.

## Making a script

*Add component > Scripts > New script…* in the Inspector makes a file in `assets/scripts` and opens it in the program that you edit such files with.
To use one that is there, choose *Add script…*, or drag it from the Assets panel onto an object.

Beside your scripts, the editor puts a file `oryn.pyi`. It describes everything that scripts can use, so that editors such as Visual Studio Code can complete names, show explanations and point out mistakes.

Prefer to draw? Tick *As a graph* when you make a script. See [scripts as graphs](graphs.md).

## The most important things

| You want to… | |
|---|---|
| Do something in each frame | `def update(self, dt)`; see [when functions are called](events.md) |
| Change the object itself | `self.entity.position`, `.light`, `.material`…; see [Entity](api/entity.md) |
| Set values in the editor | [Values in the Inspector](properties.md) |
| Move things | [Moving and physics](movement.md) |
| Create, find and remove objects, or wait | [Creating, finding, timers](world.md) |
| Let something happen step by step, or fade | [Things that take a while](time.md) |
| Ask what the player does | [Input](input.md) |
| Change levels, save the game | [Levels and saved games](saving.md) |
| Show a text or a menu | [Menus and displays](../guides/menus.md) |

## Rules to remember

- **Multiply by `dt`** whatever happens over time: `speed * dt`. Otherwise the game is faster on faster computers.
- **Never wait** with `time.sleep` or long loops, because the whole game waits. Use [`yield`](time.md) or [`game.after`](world.md#timers).
- **Positions can't be changed in part**, only replaced: `entity.position += (0, 1, 0)` works, `entity.position.y = 1` doesn't. Use `entity.position = entity.position.replace(y=1)`.
- **Save while the game runs.** Running scripts get the new code and keep their values.

## What scripts can do

All of Python's standard library is there, such as `random`, `math` and `json`, but no packages from elsewhere. Scripts can import other files from their own folder.

!!! warning "Scripts can do anything that you can"
    They can also delete files. Those in your own new projects run at once. When you open the project of someone else, the editor asks before it runs any.
    Only agree if you trust where it comes from.
