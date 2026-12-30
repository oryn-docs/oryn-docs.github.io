---
description: "What players can change: volumes, screen, picture quality and keys."
---

# Game settings

Volumes, full screen, keys: what players want to change differs from game to game. The engine knows the usual settings and does what they say. Your project decides which of them its players can change.

## Choosing them

*View > Game Settings* lists them. Tick what players can change, and set what it is at first. The rest stays as it is there. This needs a [project](projects.md).

![The Game Settings window](../img/game-settings.webp){ width="558" height="620" }

| Setting | Name in scripts | |
|---|---|---|
| Full screen, Resolution | `fullscreen`, `resolution` | How the game starts is set in *View > Project* |
| Vertical sync | `vsync` | Waits for the screen, so that pictures aren't torn |
| Frame rate limit | `fps_limit` | Saves power and keeps laptops quiet |
| Picture quality | `quality` | Low to very high; *Automatic* suits the graphics card. See [below](#picture-quality) |
| Resolution scale | `render_scale` | Draws the scene smaller and enlarges it. Menus stay sharp |
| Steady picture | `steady_picture` | On at first: smooth edges, nothing shimmers. See [below](#steady-picture) |
| Upscaling | `upscaling` | How a scene that is drawn smaller becomes large: *Built in* or *AMD FSR 2*. See [below](#upscaling) |
| HDR, HDR brightness | `hdr`, `hdr_brightness` | Only in projects with [HDR](#hdr-screens) |
| Volume, and that of each group | `volume`, `volume:Music`… | Multiplies the [volumes of the scene](sound.md#volumes) |
| Camera speed, Invert | `sensitivity`, `invert_x`, `invert_y` | For cameras that players turn |
| Vibration | `vibration` | Whether gamepads [shake](../scripting/input.md#vibration) |
| Language | `language` | Only in projects with [several languages](languages.md). *Automatic* is that of Windows |
| Keys | | Players can change the [Input Mapping](../scripting/input.md) for themselves |

!!! note
    Full screen, resolution, vertical sync, frame rate, quality and HDR only change something in the finished game and in `OrynPlayer`, not in the editor.

## A menu for them

*UI > Settings menu* in the Hierarchy adds a menu with everything that is ticked. It works without a script.

![The settings menu](../img/settings-menu.webp){ width="960" height="682" }

It is made of ordinary [panels, sliders and buttons](menus.md). Change colours, texts and order as you like, or delete what you don't need. If you tick more settings later, add a slider, toggle or button by hand, and choose what it is for under *Setting* in the Inspector:

| Part | With a *Setting* |
|---|---|
| Slider | Changes a number, such as a volume |
| Toggle | Switches something on or off |
| Button | Goes to the next choice, waits for a new key, sets everything back, or closes the menu |
| Text, Bar | Shows the value |

**Keys** have two buttons in each row: click one, then press the new key. The second one is for another key that does the same; ++backspace++ takes it away again. If another action uses the key already, the two swap.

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

## Picture quality

| | Low | Medium | High | Very high |
|---|---|---|---|---|
| Edges smoothed (MSAA) | – | 2x | 4x | 8x |
| Resolution of the scene | 75 % | 85 % | 100 % | 100 % |
| Shadows of the sun | 2 ranges, near | 3 ranges | 4 ranges | 4 ranges, sharpest |
| Dark corners | – | yes | yes | finest |
| Soft edges of smoke | – | yes | yes | yes |
| Largest textures | 1024 | 2048 | 4096 | 4096 |

A new player starts with *Automatic*, which goes by the memory of the graphics card. Under *Picture quality* in the Game Settings window, untick levels that your game shouldn't offer.

To see your game as others do, choose a level under *View > Picture Quality*. It only changes the editor. *View > Performance* shows what it costs.

### Steady picture

Fences, wires and bricks far away tend to flicker when the camera moves. *Steady picture* mixes each picture with the ones before it, so that they stay calm. It also brings back most of the detail when the scene is drawn smaller than the window:

![A character and thin bars at low quality, with and without Steady picture](../img/steady-picture.webp){ width="1000" height="400" }

This is a small part of the window at *Low*, enlarged four times.

It is on at first. The picture gets a little softer by it, so some players prefer it off: tick the setting to let them choose. Without it, *Low* smooths edges 2x and *Medium* draws the scene at 100 %. In the editor, it is *View > Steady Picture*.

### Upscaling

With *Steady picture* and a *Resolution scale* below 100 %, *Upscaling* decides how the picture becomes as large as the window:

- *Built in* is the fastest, and good down to about two thirds of the resolution.
- *AMD FSR 2* keeps small and moving things sharper at half of the resolution. It takes the graphics card a little longer: 0.6 ms in Full HD on an RTX 3070 Ti Laptop. It is made for cards of every make.

It pays off where the scene itself takes long, for example on 4K screens. Tick both settings to let players choose. To compare them in the editor, use *View > Resolution*; agents use the tool `set_quality` with `scale` and `fsr`.

## HDR screens

HDR screens show fire, lamps and the sun much brighter than white paper. Tick *HDR screens* in *View > Project* if your game should use that.

- It is only used where HDR is on in the Windows display settings. Everyone else sees the usual picture.
- Players can turn it off, and change the brightness, if you tick these settings.
- The editor always shows the usual picture. Try HDR in the finished game or with `OrynPlayer`.

## Where they are kept

Each player's changes are in `%LOCALAPPDATA%\<name of the game>\settings.json`, apart from [saved games](../scripting/saving.md): loading a game doesn't change the volume. Only what a player has changed is in the file, so everyone else gets new defaults with an update of your game.

While you test in the editor, your own changes are kept as well. *Forget what I have set* in the window shows you the game as a new player sees it.
