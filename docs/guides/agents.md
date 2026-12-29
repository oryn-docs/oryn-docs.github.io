# AI agents

Agents such as Claude Code can work in the open editor: build a level, change values, play the game in exact steps, and look at the result. You see every change at once, and each is one step to undo.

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
| Can edit and write scripts | Also write Python files in the asset folder |

!!! warning "Think before you allow scripts"
    Scripts can do anything on your computer that you can. Read what an agent has written before you play.

Only programs on your own computer can connect, and web pages can't. But there is no password: while it is on, any program that you run could use it. Agents can't discard unsaved changes or replace other files without saying so explicitly.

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

- *Activity* shows what the agent has done.
- Ask it to **test**: with `step_simulation` it can hold keys, advance the game by an exact time, and read what happened.
- Point to things by selecting them; the agent sees what is selected.
- Agents can't hear, but can measure which sounds play and how loud they are.
