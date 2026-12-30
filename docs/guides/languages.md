---
description: "Texts of a game in several languages: a table that is found, translated and shown by itself."
---

# Languages

Write your game in one language. A table then says what each text is called in others, and players see the one of their Windows or the one they choose.

## The table

1. Save your scenes, then open *View > Languages* and say which language the game is written in.
2. *Make a table of the texts* finds all of them: in menus, in scripts and in the settings menu.
3. *Add language...*, under the name that its speakers use, such as `Deutsch` or `日本語`.
4. Fill in the column. What is empty stays in the first language.

![The Languages window with a column for each language](../img/languages.webp){ width="760" height="519" }

*Find texts* adds what is new later on, and *Only what is missing* shows what is left to do. Under *In the viewport*, choose a language to see the menus of your scene in it, because words are often longer than in English.

The table is `assets/texts.csv`. *Open file* shows it in your spreadsheet program, and it can be sent to a translator. The editor and the running game notice when it is saved.

!!! note
    A row belongs to a text by its first column. If you change the text in a scene, change it there, too.

## What players see

A game starts in the language of the player's Windows if the table has it, otherwise in the first one. To let players choose, tick *Language* in [View > Game Settings](settings.md); a new settings menu then has a button for it.

## Scripts

Menus look up **whole** texts by themselves, so `label.ui.text = "Game over"` needs nothing else. For texts that are put together, translate the part that stays the same:

```python
label.ui.text = game.translate("Points: {}").format(points)
```

*Find texts* finds what is written in quotes inside of `game.translate(...)`. `game.language` is the name of the language that is shown, and `game.settings["language"] = "Deutsch"` changes it. In [graphs](../scripting/graphs.md), there is a node *Translate*.

What players write into text fields is never translated.

## Letters

The usual font has Latin, Greek and Cyrillic letters. Chinese, Japanese, Korean, Thai and symbols come from the fonts of Windows. With a [font of your own](menus.md#fonts), letters that it doesn't have are taken from there as well.

Languages that are written from right to left, such as Arabic and Hebrew, and those whose letters join, such as Hindi, aren't supported yet.
