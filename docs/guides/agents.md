# AI agents

Agents such as Claude Code can work in the open editor: build a level, change values, play the game in exact steps, [test it](testing.md), and look at the result. You see every change at once, and each is one step to undo.

This uses [MCP](https://modelcontextprotocol.io), a standard that many agents know.

## Switching it on

1. Turn on **AI Agent** in the bar below the menu. It is off until you do.
2. In the folder of the engine, Claude Code finds it by itself. Elsewhere, run once:

```powershell
claude mcp add --transport http vulkan-engine http://127.0.0.1:8765/mcp
```

*Connect…* shows this command with a button to copy it.

## What it may do

| Choose in the bar | |
|---|---|
| Read-only | Look at the scene and take pictures |
| Can edit | Change the scene, play, and build the game |
| Can edit and write scripts | Also write [Python files and graphs](../scripting/graphs.md) in the asset folder |

!!! warning "Think before you allow scripts"
    Scripts can do anything on your computer that you can. Read what an agent has written before you play.

Only programs on your own computer can connect, and web pages can't. But there is no password: while it is on, any program that you run could use it. Agents can't discard unsaved changes or replace other files without saying so explicitly.

## Working side by side

- **What it has changed** is outlined in blue for a few seconds, in the viewport and in the hierarchy.
- **Undo its last steps** in the bar takes back all that it did since you last changed something yourself.
- **Lock** what it must not touch: right-click an object in the hierarchy. Only you can unlock it.
- **Allow scripts…** in the bar lets the scripts of the project run, without having to play first. An agent can ask for it, but not decide it.
- **Its pictures** don't disturb you: it can look from any place while your view stays where it is, also while the window is minimized.

## Without a window

For an agent that works alone, start the editor hidden. It works on the project as usual, also with pictures, and needs a graphics card:

```powershell
VulkanEngine.exe "My Game.oryn" --mcp 8766 --hidden
```

The number is the port, which goes into the address for the agent. End it with ++ctrl+c++; it can't ask whether to save, so let the agent do that.

## This documentation for agents

Agents read these pages best as plain text. Give yours one of these addresses, or put it in the instructions of your project, such as `CLAUDE.md` or `AGENTS.md`:

| | |
|---|---|
| <https://oryn-docs.github.io/llms.txt> | What there is, with links to all pages as Markdown |
| <https://oryn-docs.github.io/scripting/llms-full.txt> | Everything about scripts in one file, with the whole API |
| <https://oryn-docs.github.io/scripting/oryn.pyi.txt> | Only the API |
| <https://oryn-docs.github.io/llms-full.txt> | All pages in one file |

An agent that is connected to the editor doesn't need them for scripts: `get_script_api` tells it the same about the version that you use.

## Good to know

- If you don't read code, ask for a **graph** instead of a script: then you see what it does, and can change it.
- *Activity* shows what the agent has done.
- Ask it to **test**: with `step_simulation` it can hold keys, advance the game by an exact time, and read what happened. For a graph, it also learns which nodes were done, and with which values.
- Ask it to **check the scene** when it has finished: `check_scene` finds things that float, bodies inside of each other and goals that cannot be reached.
- Ask for **explained pictures**: with names, boxes, collision shapes or walkable ground drawn in, it understands a level much better.
- In a multiplayer game, it can **play with itself**: the tool `multiplayer` adds players who join your running game, holds their keys, and shows what each of them sees, also with a slow connection. You find them in *View > Multiplayer*.
- Let it write [game tests](testing.md). They show in seconds whether something that worked still does.
- Point to things by selecting them; the agent sees what is selected.
- Agents can't hear, but can measure which sounds play and how loud they are.
