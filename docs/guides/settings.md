# Game settings

Volumes, full screen, keys: what players want to change differs from game to game. The engine knows the usual settings and does what they say. Your project decides which of them its players can change.

## Choosing them

*View > Game Settings* lists them. Tick what players can change, and set what it is at first. The rest stays as it is there. This needs a [project](projects.md).

![The Game Settings window](../img/game-settings.webp){ width="562" height="618" }

| Setting | Name in scripts | |
|---|---|---|
| Full screen, Resolution | `fullscreen`, `resolution` | How the game starts is set in *View > Project* |
| Vertical sync | `vsync` | Waits for the screen, so that pictures aren't torn |
| Frame rate limit | `fps_limit` | Saves power and keeps laptops quiet |
| Volume, and that of each group | `volume`, `volume:Music`… | Multiplies the [volumes of the scene](sound.md#volumes) |
| Camera speed, Invert | `sensitivity`, `invert_x`, `invert_y` | For cameras that players turn |
| Keys | | Players can change the [Input Mapping](../scripting/input.md) for themselves |

!!! note
    Full screen, resolution, vertical sync and frame rate only change something in the finished game and in `OrynPlayer`, not in the editor.

## A menu for them

*UI > Settings menu* in the Hierarchy adds a menu with everything that is ticked. It works without a script.

![The settings menu](../img/settings-menu.webp){ width="990" height="592" }

It is made of ordinary [panels, sliders and buttons](menus.md). Change colours, texts and order as you like, or delete what you don't need. If you tick more settings later, add a slider, toggle or button by hand, and choose what it is for under *Setting* in the Inspector:

| Part | With a *Setting* |
|---|---|
| Slider | Changes a number, such as a volume |
| Toggle | Switches something on or off |
| Button | Goes to the next choice, waits for a new key, sets everything back, or closes the menu |
| Text, Bar | Shows the value |

Only one thing is up to you: opening it. This script belongs on a button of your main menu or pause menu.

```python title="settings_button.py"
--8<-- "recipes/settings_button.py"
```

!!! tip
    Turn off *Visible* for the menu in the Inspector while you work on the level.

## Settings of your own

At the bottom of the window, type a name such as `difficulty`, and choose whether it is something *on or off*, a *number* or a *choice*. Scripts ask for it by this name:

```python title="difficulty.py"
--8<-- "recipes/difficulty.py"
```

`on_setting` is called in **every** script when the player changes something. All functions of `game.settings` are [in the reference](../scripting/api/game.md#settings).

## Where they are kept

Each player's changes are in `%LOCALAPPDATA%\<name of the game>\settings.json`, apart from [saved games](../scripting/saving.md): loading a game doesn't change the volume. Only what a player has changed is in the file, so everyone else gets new defaults with an update of your game.

While you test in the editor, your own changes are kept as well. *Forget what I have set* in the window shows you the game as a new player sees it.
