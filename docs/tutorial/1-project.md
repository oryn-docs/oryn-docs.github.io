# 1. A new project

## Make the project

Choose *File > New Project*, name it `Gem Hunt`, pick a folder and press *Create*. The project opens with a scene that can be played at once: a floor, a sun, a character and a camera.

![A new project: a character on a grey floor](../img/new-project.webp){ width="1600" height="664" }

Press ++ctrl+p++ and click into the picture. ++w++ ++a++ ++s++ ++d++ move, the mouse looks around, ++space++ jumps and ++shift++ runs. ++esc++ frees the mouse, and ++ctrl+p++ stops the game.

On disk, a project is a folder:

```text
Gem Hunt/
├── Gem Hunt.oryn     the project: open this one
├── assets/           models, sounds, scripts
└── scenes/
    └── Main.scene
```

## Build the yard

Walls are stretched cubes. Click *Cube* in the Hierarchy, and in the Inspector:

1. set *Name* to `Wall left`,
2. set *Position* to −10, 1.25, 0 and *Scale* to 0.5, 2.5, 20,
3. set *Body* under *Physics* to **Static**, so that it doesn't fall over,
4. choose a colour under *Material*.

Then press ++ctrl+d++ to duplicate it, and change name, position and scale for the others:

| Name | Position | Scale |
|---|---|---|
| Wall right | 10, 1.25, 0 | 0.5, 2.5, 20 |
| Wall back | 0, 1.25, 10 | 20.5, 2.5, 0.5 |
| Wall front left | −5.75, 1.25, −10 | 8.5, 2.5, 0.5 |
| Wall front right | 5.75, 1.25, −10 | 8.5, 2.5, 0.5 |
| Hiding place 1 | −4, 1.25, −5 | 4, 2.5, 0.5 |
| Hiding place 2 | 5, 1.25, 2 | 0.5, 2.5, 5 |
| Door | 0, 1.25, −10 | 3, 2.5, 0.3 |

Give the door another colour. It closes the gap in the front wall, and gets its script [in step 3](3-score-and-door.md).

!!! tip
    Hold the right mouse button and use ++w++ ++a++ ++s++ ++d++ to fly around your yard. More under [moving around](../start/editor.md#moving-around).

Save with ++ctrl+s++, and play again: you can't leave any more.

[Next: your first script](2-first-script.md){ .md-button .md-button--primary }
