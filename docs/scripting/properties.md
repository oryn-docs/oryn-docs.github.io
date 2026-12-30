# Values in the Inspector

Values that you assign directly in the class can be set for each object in the Inspector:

```python title="properties.py"
--8<-- "recipes/properties.py"
```

- The **comment** behind a value becomes its explanation.
- Names that start with `_` or are all capitals are **not shown**.
- The editor reads the values without running the file.
- Only differences are stored: if you change a default in the script, all objects that haven't set their own value get the new one. The arrow beside a value brings back the default.

![Values of a script in the Inspector](../img/script-kinds.webp){ width="327" height="668" }

## Pointing to other objects

`Entity | None = None` makes a list of the objects in the scene. That is better than finding objects by their name, because it still works after you rename them. If nothing is chosen, it is `None`:

```python
if self.owner:
    self.owner.play_sound()
```

An entity that has been destroyed is false in conditions as well, so this one check covers both.

## One of several texts

`Literal` makes a list to choose from:

```python
from typing import Literal
from oryn import Script

class Guard(Script):
    mood: Literal["calm", "nervous", "angry"] = "calm"
```

## Lists

A list can have numbers, texts, true or false, `Vec3` or objects, but only one of these kinds:

```python
from oryn import Entity, Script

class Patrol(Script):
    way: list[Entity] = []     # where it goes, one after another
    drops = ["Coin", "Heart"]  # what it leaves behind
```

For an empty list, say what belongs into it, as with `way`. In the Inspector, *Add* adds one, and the number in front can be dragged to another place. Each object gets a list of its own.

## Values of one object

What each object needs for itself, but nobody has to set, belongs into `start`:

```python
def start(self):
    self.health = 100
    self.visited = {}  # never put this into the class: all objects would share one
```
