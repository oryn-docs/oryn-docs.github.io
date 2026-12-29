---
hide: [navigation, toc]
---

# Oryn

Oryn is a game engine for Windows with a real-time editor. You build a level in the editor, write the game in Python, and turn it into a
program that runs on its own. AI agents can work in the same scene as you, if you let them.

[Make your first game](tutorial/index.md){ .md-button .md-button--primary }
[Script reference](scripting/api/index.md){ .md-button }

![The Oryn editor with the level of the tutorial: a walled yard with gems, a guard and a door](img/level.webp){ width="1600" height="900" }

```python
from oryn import Script


class Spinner(Script):
    """Turns around its upright axis."""
    speed = 90.0  # degrees per second

    def update(self, dt):
        self.entity.rotate((0, 1, 0), self.speed * dt)
```

That is a complete script. `speed` can be set for each object in the editor, and the game goes on with your changes when you save the file.

| Where to go | |
|---|---|
| [Get started](start/index.md) | Build the engine and find your way around the editor |
| [Tutorial](tutorial/index.md) | A small game from an empty project to a finished program, in six steps |
| [Scripting](scripting/index.md) | How scripts work, with [recipes](scripting/recipes.md) to copy |
| [Guides](guides/index.md) | Landscapes, players, physics, menus, animation, sound, builds and agents |
