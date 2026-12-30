---
description: What the engine needs, how to build it, and how to start it.
---

# Get started

## What you need

- Windows 10 or 11 and a graphics card that supports Vulkan 1.3
- Visual Studio 2022 with *Desktop development with C++*
- The [Vulkan SDK](https://vulkan.lunarg.com/)

There is no ready-made download yet, so you build the engine yourself. Everything else, including Python for scripts, is downloaded by the build.

## Build and start

```powershell
git clone https://github.com/AnthonyH26/Oryn.git
cd Oryn
cmake -S . -B build -G "Visual Studio 17 2022" -A x64
cmake --build build --config Release
.\build\Release\VulkanEngine.exe
```

The first build takes a while because of the libraries. You can also open the folder in Visual Studio and press ++f5++.

!!! tip "Release or Debug?"
    Use *Release* to make games: it is much faster. *Debug* checks the engine itself while it runs.

## Look around

*File > Open Project* and choose `Oryn Demo.oryn` in the folder of the engine. Its scene `character.scene` has a character, stairs, a sliding door and gems.
Press ++ctrl+p++ to play, click into the picture, and move with ++w++ ++a++ ++s++ ++d++ and the mouse. ++esc++ frees the mouse, ++ctrl+p++ stops.

There are finished small games to look into, too, in the folder `examples` of the engine. When you press play for the first time, the editor asks whether their scripts may run.

| Project | What it shows |
|---|---|
| `examples/Gem Hunt` | The game that [the tutorial](../tutorial/index.md) makes: gems, a door, a guard, a pause menu, and [tests](../guides/testing.md) |
| `examples/Graph Gem` | Gems that count and come back, [drawn as a graph](../scripting/graphs.md) without any code |

Then go on with [the editor](editor.md), or start right away with [the tutorial](../tutorial/index.md).
