---
description: Where settings and logs are, and what to do when something doesn't work.
---

# Help with problems

| Problem | What helps |
|---|---|
| The editor doesn't start | Update the driver of the graphics card; it has to support Vulkan 1.3 |
| It is slow | Use a *Release* build. *View > Performance* shows where the time goes, and [measuring](testing.md#has-it-become-slower) whether a change made it slower |
| The first start takes longer | The graphics driver compiles the shaders once, and again after an update of the driver |
| Everything is dark | The scene has no light: add a *Directional light*, or a sky [by the time of day](sky.md) or [from a picture](effects.md#a-picture-as-the-sky) |
| Scripts don't run | The editor asked whether to run them, and you chose *Play without scripts*. Press play again |
| A script has a red message | See [finding mistakes](../scripting/debugging.md) |
| Objects fall through the floor | The floor needs *Physics* with *Body* *Static* |
| The mouse is gone while playing | ++esc++ frees it, ++ctrl+p++ stops the game |
| A model is missing after moving files | Choose it again under *Mesh*. Next time, move files with [*Rename or move*](projects.md) in the Assets panel, which corrects everything that uses them |
| The editor crashed | Start it again: it offers your unsaved changes. *View > Error Log* tells more |

Settings and logs of the editor are in `%LOCALAPPDATA%\Oryn Editor`.

Found a mistake in the engine or on these pages? [Report it on GitHub](https://github.com/AnthonyH26/Oryn/issues), with the lines of the error log if there are any.
