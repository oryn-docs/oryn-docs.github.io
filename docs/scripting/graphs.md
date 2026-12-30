---
description: Scripts drawn with nodes and lines instead of written in Python, step by step, and the file format.
---

# Scripts as graphs

Scripts can also be **drawn**: with nodes for what happens and what is done, and lines between them. No code has to be written.
A graph can do most of what Python can, runs just as fast, and works in the same places: values in the Inspector, changes while the game runs, saved games, multiplayer and finished games.

![A graph for a gem: when the player enters, points are added to the score, a text shows it, and the gem is destroyed](../img/graph.webp){ width="1579" }

- **Green** nodes say *when* something happens.
- **White** lines lead from there to what is done, one after another.
- **Coloured** lines carry values from one node to another. Grey nodes only work out values.

## A gem to collect

The graph in the picture belongs to a gem that a player can walk into. The scene needs an object with the name *Player*, a text with the name *Score* (*UI > Text* in the Hierarchy),
and the gem, whose *Physics > Body* is a *Trigger*.

1. Select the gem and choose *Add component > Scripts > New script…* in the Inspector. Tick **As a graph**, call it `gem`, and press *Create*. The graph opens, with an example that turns the object.
   Drag with ++shift++ around all of its nodes and press ++delete++.
2. **Right-click** the empty plane, type `enters` and choose *When something enters*. Click the node and write `Player` for *Only*, so that nothing else counts.
3. **Drag from the white arrow** of the node to an empty place. A menu shows what fits there. Choose *Add to game value*. It adds 1 to a value of the game with the name `score`.
4. Drag on from its arrow, and choose *Set text*. It needs to know which object: drag from its blue dot *entity* to the left, choose *Find*, and give it the name `Score`.
5. Drag from its yellow dot *text* to the left, choose *Join texts*, and write `Score: ` for *a*. Then drag a line from *total* of the second node to *b*.
6. Drag from the arrow of *Set text* and choose *Destroy*. Without a line to its *entity*, it means the object that the graph belongs to.
7. Press **Play**.

Everything is saved at once, also while the game runs. ++ctrl+z++ in the window takes back the last step.

### Different gems

Choose *Add variable* on the left, call it `points`, and drag from *by* of *Add to game value* to the left: the menu offers *Get points*. As *Inspector* is ticked,
each gem now has its own number of points in the Inspector.

!!! example "A finished one to look at"
    `examples/Graph Gem/Graph Gem.oryn` in the folder of the engine has gems that turn, count, and come back after a while, all from one graph.

## Seeing it run

Play the game while the graph is open in *View > Graph*:

![A graph while the game runs: the nodes that were just done have a green outline and a number](../img/graph-running.webp){ width="1266" }

- **Green outlines and lines** show what has just been done. They fade after a moment.
- **The number** in the head of a node says how often it was done. A node without one was never reached: look at the condition before it.
- **Small labels** beside the dots are the last values.
- **Several objects** with the same graph: select one in the hierarchy to see its own. The top says which one it is.

Pause the game to look at it in peace. This only takes time for the graph that you look at, and none in a finished game.

## Things to know

- **What a line means**: an arrow has only one line leading away from it. To do two things, let one follow the other, or use *One after another*. Several lines may lead *to* the same node.
- **Over time**: *In each frame* runs many times per second. Multiply speeds by its *seconds*, or the game is faster on faster computers. *Move over time*, *Turn over time* and *Change over time* do all of it with one node.
- **Waiting**: *Wait* goes on later, without stopping the game. What was known before, such as who came in, still is.
- **Dots of another colour** can be linked if the value can be turned into what is needed: an object becomes its position or its name, and anything becomes a text.
- **Nothing linked** to a dot means the value that the node shows. Click the node to change it.
- **Other objects**: use *Find*, or a variable of the type *Object*, which is chosen in the Inspector. *Call function* starts a *Function* of another script, whether it is a graph or Python.
- **Something missing?** *Get property* and *Set property* reach everything that [components](api/components.md) have, such as `light.intensity`. The nodes *Expression* and *Python* take a few lines of code.
- **Mistakes** are named at the top, with the node; click there to go to it. Errors during the game, too: `gem.graph, node 6 (Set text): …`.
- **On to Python**: *Show as Python* shows what the graph becomes. Copy it into a `.py` file to go on by hand. There is no way back from Python to a graph.

[All nodes](nodes.md) lists what there is.

## The file

A graph is a `.graph` file with JSON, one line for each node and line, so that changes can be compared. AI agents write it with the tool `write_script`, and `get_graph_nodes` explains it to them.

```json title="gem.graph"
--8<-- "recipes/gem.graph"
```

| | |
|---|---|
| `description` | Shown where the graph is used |
| `everywhere` | `true`: runs on every computer in a multiplayer game, see [playing together](../guides/multiplayer.md) |
| `variables` | `name`, `type` (`number`, `bool`, `text`, `vector`, `entity` or `list`) and `value`. Also `hint`, `"shown": false` for those that are not in the Inspector, and `"shared": true` |
| `nodes` | A number of its own (`id`), the `kind`, and `values` for inputs without a line. `at` is where it is; without it, the editor finds a place. `note` is for people |
| `links` | From an output to an input: `["1.then", "2.do"]` |

Files that nodes name, such as sounds and prefabs, are relative to the graph. When you [rename or move them](../guides/projects.md) in the editor, graphs are corrected by themselves.

!!! warning "Graphs are programs, too"
    They can contain Python. So the same is true as for [scripts](index.md#what-scripts-can-do): only allow those of people that you trust.
