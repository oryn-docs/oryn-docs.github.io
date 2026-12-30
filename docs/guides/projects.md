# Projects and builds

## The project

A project is one file, such as `Gem Hunt.oryn`, with `assets/` and `scenes/` beside it. Open it with *File > Open Project*, by dragging it into the editor, or with a double-click in Windows, once *File > Open .oryn Files by Double-Click* is ticked. *View > Project* has its settings.

Keep everything that the game uses inside of the project folder. Files outside work on your computer, but get lost when you move the folder; a build points them out.

## Renaming and moving files

Right-click a file in the *Assets* panel and choose *Rename or move*. Put a folder in front of the name to move it there, such as `walls/red bricks.png`. The folder is made if there is none.

![The window for renaming a file](../img/rename.webp){ width="459" height="142" }

Every scene, prefab, material and model of the project that uses the file uses it under its new name from then on. *Undo* doesn't bring the old name back, but you can rename it again.

!!! warning
    If you move files in Windows Explorer instead, what used them no longer finds them.

Scripts are yours, so the editor doesn't change them. It tells you which line names the file:

```text
assets/scripts/build.py has to be corrected by hand, line 4
```

### Scenes

*File > Rename Scene* renames the open scene. *View > Project* has *Rename...* beside each scene. The project, its tests, graphs, and values of scripts in the Inspector use the new name from then on,
and a landscape that belongs to the scene is renamed with it. Lines of Python that name the scene are listed, for you to correct.

!!! warning
    Saved games remember the name of their scene. Those from before no longer load, so rename scenes before you give your game to others.

## The finished game

*File > Build Game* puts it into `build/<name>`.

![The Project window](../img/project.webp){ width="480" height="724" }

- **Icon, Version and Author** are what Windows shows about the program. The icon is a picture in your project, best with 256 x 256 pixels or more and nothing around it.
- **In it are** all ticked scenes and the models, textures, sounds and scripts that they use.
- **Files that scripts name** come along, such as `"../sounds/chime.wav"`. If a script puts a name together from parts, the build can't know it: add the folder under *Also in the game*.
- **The next build** only does what has changed.
- **Size**: about 14 MB, or 30 MB with scripts, plus your assets.

| Where a finished game keeps its files | |
|---|---|
| Saved games | `%LOCALAPPDATA%\<name>\saves` |
| [Settings of the player](settings.md) | `%LOCALAPPDATA%\<name>\settings.json` |
| Errors | `%LOCALAPPDATA%\<name>\errors.txt` |

### The loading screen

When `game.load_scene()` goes to a scene with many files, a bar shows how far it is, and the picture doesn't stand still. If it takes less than a moment, players don't see it at all.

For a screen of your own:

1. Make a panel with *Stretch* 1 and 1, and put pictures and texts on it.
2. Add a *Bar* or a *Text* and choose *How far a scene has loaded* as its *Setting*.
3. Save the panel as a [prefab](building.md), and delete it from the scene.
4. Choose the prefab under *Loading screen* in *View > Project*. *None* keeps the last picture until the next scene is there.

Scripts don't run on this screen.

### If the graphics card is lost

Windows sometimes resets a graphics card, such as when its driver is updated. The game then starts again by itself and goes on where it was. A game that was connected to others starts from the beginning.

### A server

For a multiplayer game with dedicated servers, *Build server* makes the server as a [program of its own](multiplayer.md#a-dedicated-server).

From a terminal, `VulkanEngine.exe --build "My Game.oryn"` does the same [without opening the editor](testing.md#without-the-editor).

Licences of the libraries are in `licences.txt` beside the game. Leave that file there when you give it to others.
