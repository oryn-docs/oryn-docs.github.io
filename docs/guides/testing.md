---
description: "Tests that play the game by themselves and say whether everything happened as it should, in the editor, by agents and in automatic builds."
---

# Testing the game

A test plays a scene by itself and says whether everything happened as it should: the door opens, the score counts, the button starts the next level. Run all of them after a change, and you know what still works.

They run without a window and faster than the game, in exact steps. The same test always takes the same course.

## Making one

*View > Game Tests* needs a [project](projects.md). Give the test a name, choose its scene, and add steps:

![The window with a test](../img/game-tests.webp){ width="818" height="500" }

| Step | |
|---|---|
| **Hold** | Holds actions of the [input mapping](../scripting/input.md) for some seconds, such as *Move* and *Jump* |
| **Walk** | Moves the player along the axes of the world, wherever the camera looks |
| **Wait** | Lets time go by |
| **Click** | A button or toggle, by its name |
| **Type** | Into the text field that is chosen |
| **Expect** | Something has to be so now, or the test fails |

With **until**, *Hold*, *Walk* and *Wait* go on until something is as expected, and fail if it takes longer. That is better than guessing how long a way takes.

A script that stops with an error always fails the test.

## What can be expected

| | For example |
|---|---|
| An object exists, or is gone | The gem after collecting it |
| An object is near another one, or a place | The player is within 1 m of *Goal* |
| A property of an object | `position`, `velocity`, `ui.text`, `light.intensity` |
| A value of its script | `gems` for `self.gems` |
| A value of the game | `level` in `game.data` |
| An event has happened | `triggerEnter` of the player, or `log` with a text that a script prints |
| The scene | *Level 2* |
| The game has ended | |

## The file

Tests are `.test` files in the folder `tests` of the project. One can also write them by hand:

```json
{
  "about": "Collecting a gem counts",
  "scene": "scenes/Level 1.scene",
  "steps": [
    {"move": [0, -1], "seconds": 10, "until": {"entity": "Player 1", "script": "gems", "is": 1}},
    {"expect": {"entity": "Score", "property": "ui.text", "contains": "1"}},
    {"expect": {"entity": "Gem", "exists": false}}
  ]
}
```

Values are compared with `is`, `isNot`, `atLeast`, `atMost` or `contains`.

## Without the editor

Both of these run in a terminal and need no window or graphics card, so a server for automatic builds can do it:

```powershell
VulkanEngine.exe --test "My Game.oryn"
VulkanEngine.exe --build "My Game.oryn"
```

`--test` can be followed by single tests, such as `tests/Door.test`. They end with the code 0 if all went well. `--build` takes `--output folder`, and `--server` for a [dedicated server](multiplayer.md#a-dedicated-server).

!!! warning "Scripts run without asking"
    Whoever starts `--test` in a terminal wants the scripts of the project to run. In the editor, only those run that you have allowed.
