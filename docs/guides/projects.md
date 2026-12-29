# Projects and builds

## The project

A project is one file, such as `Gem Hunt.oryn`, with `assets/` and `scenes/` beside it. Open it with *File > Open Project*, by dragging it into the editor, or with a double-click in Windows, once *File > Open .oryn Files by Double-Click* is ticked. *View > Project* has its settings.

Keep everything that the game uses inside of the project folder. Files outside work on your computer, but get lost when you move the folder; a build points them out.

## The finished game

*File > Build Game* puts it into `build/<name>`.

![The Project window](../img/project.webp){ width="478" height="736" }

- **In it are** all ticked scenes and the models, textures, sounds and scripts that they use.
- **Files that scripts name** come along, such as `"../sounds/chime.wav"`. If a script puts a name together from parts, the build can't know it: add the folder under *Also in the game*.
- **The next build** only does what has changed.
- **Size**: about 14 MB, or 30 MB with scripts, plus your assets.

| Where a finished game keeps its files | |
|---|---|
| Saved games | `%LOCALAPPDATA%\<name>\saves` |
| [Settings of the player](settings.md) | `%LOCALAPPDATA%\<name>\settings.json` |
| Errors | `%LOCALAPPDATA%\<name>\errors.txt` |

For a multiplayer game with dedicated servers, *Build server* makes the server as a [program of its own](multiplayer.md#a-dedicated-server).

From a terminal, `VulkanEngine.exe --build "My Game.oryn"` does the same [without opening the editor](testing.md#without-the-editor).

Licences of the libraries are in `licences.txt` beside the game. Leave that file there when you give it to others.
