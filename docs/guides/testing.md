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
| **Picture** | Keeps what the player sees at this moment, in the folder `build/test pictures` of the project |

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

## Pictures

Numbers can't tell whether a sword is in the hand or beside it. A *Picture* step (`{"picture": "The fight"}` in the file) keeps what the player sees at that moment as a PNG of 1920 x 1080. The game stands still while it is taken, so tests take the same course with and without it.

These tests are drawn from their first frame, so they take longer, and need a graphics card. In a terminal, say where the pictures should go. Without `--pictures` the steps are passed over, and no graphics card is needed:

```powershell
VulkanEngine.exe --test "My Game.oryn" tests/Fight.test --pictures shots
```

Agents get the paths of the pictures in the result of a test, and can look at them.

## With several players

In a project with [multiplayer](multiplayer.md), type names at *Who joins*. The test then hosts the game, and these players join before the first step, each with a copy of the game. Every step can be one of theirs:

```json
{
  "about": "Ben can open the door for everybody",
  "scene": "scenes/Level 1.scene",
  "players": ["Ben", "Cleo"],
  "delay": 50,
  "steps": [
    {"player": "Cleo", "hold": {"Move": [0, 1]}},
    {"player": "Ben", "click": "Open"},
    {"player": "Cleo", "until": {"entity": "Door", "property": "position", "atLeast": [0, 2, 0]}, "seconds": 5}
  ]
}
```

- Without `player`, a step is one of the first player, or looks at the server if the project only has dedicated ones.
- *during the next steps, too* (no `seconds` in the file) lets a player go on while others do something.
- `delay` in milliseconds for each message and `loss` in percent make the connection worse.
- Such a test takes as long as it plays, and its course can differ a little each time, as messages do. Use *until* rather than exact times.

## Without the editor

Both of these run in a terminal and need no window or graphics card (except for [pictures](#pictures)), so a server for automatic builds can do it:

```powershell
VulkanEngine.exe --test "My Game.oryn"
VulkanEngine.exe --build "My Game.oryn"
```

`--test` can be followed by single tests, such as `tests/Door.test`. They end with the code 0 if all went well. `--build` takes `--output folder`, and `--server` for a [dedicated server](multiplayer.md#a-dedicated-server).

!!! warning "Scripts run without asking"
    Whoever starts `--test` in a terminal wants the scripts of the project to run. In the editor, only those run that you have allowed.

## Has it become slower?

After a larger change to your game, compare how fast its scenes are:

```powershell
VulkanEngine.exe --measure "My Game.oryn" --output before.json
# ... change something ...
VulkanEngine.exe --measure "My Game.oryn" --compare before.json
```

Every scene is played for some seconds, several times, without a window that you see. For each, it tells how many milliseconds a frame takes:

| | |
|---|---|
| `game` | Scripts, physics, animation and menus, on the processor |
| `drawing` | Preparing the picture, on the processor |
| `graphics` | Drawing it, on the graphics card |

For 60 pictures per second, `game` and `drawing` together have to stay below 16 ms, and so does `graphics`. The second command says `SLOWER` for what takes clearly longer than before, and ends with the code 1 then.

`worst` is what one frame in a hundred takes longer than, on the processor and on the graphics card. If it is far above the rest, the game stutters although it is fast on average.

- Close other programs meanwhile, and keep a laptop plugged in.
- Behind the project, you can name single scenes. `--quality Low` shows how it is for players with less; the usual is *High*, at 1920 x 1080.
- No keys are pressed, so make sure that the camera of the scene shows something worth measuring from the start. Scripts run without asking, as above.
- This needs a graphics card, and results are only compared with those of the same computer.
