---
description: Buttons, stopping time, and input actions.
---

# 5. A pause menu

## A key for it

Scripts ask for **actions**, not for keys. Open *View > Input Mapping* and scroll down to *New action*. Type `Pause`, press *Add*, then *Add a key* and press ++p++. You could add a button of a gamepad, too.

![The Input Mapping window](../img/input-mapping.webp){ width="456" height="512" }

## The menu

1. *Add > User Interface > Panel*. Name it `Pause menu`, choose the middle square under *Place*, and *In a column* for its *Contents*.
2. Add four *Buttons* and drag them onto the panel in the Hierarchy. The panel puts them below each other.
3. Set the name **and** the text of the buttons to `Resume`, `Save`, `Load` and `Quit`.

![The pause menu in the editor, with its four buttons in the Hierarchy](../img/menu-editing.webp){ width="1600" height="900" }

## The script

Add a new script `pause_menu` to the panel, not to the buttons:

```python title="pause_menu.py"
--8<-- "gem_hunt/pause_menu.py"
```

- A click on a button also reaches the objects **above it in the hierarchy**. So one script on the panel serves all of its buttons, and `event.name` tells which one it was.
- With `game.time_scale = 0`, everything stands still. `update` is still called, so the key works, and so do buttons.
- While a button can be seen, the mouse pointer is free. When the menu closes, the mouse turns the view again.
- `game.save_game` saves **everything**: positions, movements, animations, timers, and the attributes of all scripts, such as the score. You don't have to write any code for it.

![The pause menu in the game](../img/pause-menu.webp){ width="987" height="587" }

`on_load` is called after a game was loaded, instead of `start`. The game was saved while the menu was open, so it has to be closed here.

!!! tip
    Turn off *Visible* for the panel in the Inspector, so that it isn't in your way in the editor. The script shows it when it is needed.

## If you like: settings

*UI > Settings menu* in the Hierarchy adds a second menu, in which players change volumes, full screen and keys. It works by itself. To open it, add a button `Settings` to the pause menu, and give that button the short script from [game settings](../guides/settings.md#a-menu-for-them).

[Next: building the game](6-build.md){ .md-button .md-button--primary }
