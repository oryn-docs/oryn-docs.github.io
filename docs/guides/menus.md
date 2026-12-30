# Menus and displays

*UI* in the Hierarchy adds parts of a menu or display. They are drawn over the picture, in the editor as well as in the finished game.

| Kind | |
|---|---|
| Panel | A background that arranges what is in it |
| Text, Picture | Shows something |
| Text field | The player can write in it, such as a name. `on_change` while they write, `on_click` after ++enter++ |
| Button, Slider, Toggle | Can be used with the mouse, the arrow keys and ++enter++, or a gamepad |
| Bar | Shows a value, such as health |

![A panel with four buttons is selected](../img/menu-editing.webp){ width="1600" height="900" }

## Where things are

- *Place* has nine squares for the edge or corner that a part keeps to. *Offset* is the distance from there.
- Sizes are in units: the screen is always **1080 units high**, so menus look the same on every screen.
- A part beneath another in the Hierarchy lies within it. *Contents* of a panel arranges its children in a column or row.
- Size 0 means: as large as its contents.

## Lists that scroll

Give a panel a size and tick *Scroll*. If its contents don't fit, players scroll with the mouse wheel, drag the bar, or go through the list with the arrow keys or a gamepad. This works for saved games, an inventory or a long text.

## Fonts

Put a `.ttf` or `.otf` file into the *Assets* panel and choose it under *Font* in the Inspector, or double-click it while a part of a menu is selected. Letters that the font doesn't have, such as Chinese ones, come from the usual fonts.

!!! warning "Fonts have licences"
    A finished game contains the font file. Make sure that its licence allows that; many free fonts do.

## Languages

A text can be shown in the language of the player: see [languages](languages.md).

## Dragging

You can also drag parts in the viewport. *View > Game UI* hides them while you work on the level.

!!! note
    While you play in the editor, the list of cameras is at the top centre and covers what is there. It isn't in the finished game.

## Scripts

```python
label.ui.text = f"Score: {score}"
health.ui.value = 75
menu.ui.visible = False      # with everything in it
log.ui.scrolled = 0          # a list, back at its top
```

A click calls `on_click` in scripts on the button and on everything above it, so **one script on the panel** is enough for a whole menu. Sliders and toggles call `on_change`:

```python
def on_click(self, event):
    if event.name == "Start":
        game.load_scene("Level 1")

def on_change(self, event):
    if event.name == "Music":
        game.set_volume("Music", event.entity.ui.value)
```

Volumes, full screen and keys don't need a script: see the ready-made menu in [game settings](settings.md#a-menu-for-them).

While something can be clicked, the mouse pointer is free and doesn't turn the view. A complete example is the [pause menu](../tutorial/5-pause-menu.md) of the tutorial.
