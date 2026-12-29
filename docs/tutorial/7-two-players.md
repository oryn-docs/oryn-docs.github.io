---
description: "The gem hunt for two or more players: hosting and joining, a character for everybody, and trying it out on one computer."
---

# 7. Playing by two

Now friends can help with the hunt. One player hosts, the others join, and all of them collect gems for the same score.

Make a copy of your project first: the game changes in several places.

## Switching it on

Choose *Peer-to-peer* in *View > Project > Multiplayer*. The players then connect directly, and the computer of whoever hosts decides what happens. It is called **the server**.

## A character for everybody

So far, the one player is part of the scene. From now on, everybody who comes gets a character, so it has to be a file from which copies can be made:

1. Drag `Camera 1` onto `Player 1` in the Hierarchy. It is beneath the player now, so each copy has a camera of its own.
2. Name the player `Hero` and add a component: *Network*.
3. Right-click it in the Hierarchy and choose **Make prefab**. The file is `assets/prefabs/Hero.prefab`.
4. Delete `Hero` from the scene.

## What is the same for everybody

Add the component *Network* to all gems, to `Door`, `Guard`, `Score` and `Game`. The server now decides about them, and the others see the same. **Their scripts only run on the server.** That is why `gem.py`, `door.py` and `hunt.py` stay exactly as they are: each gem is counted once, and the text of the score reaches everybody by itself.

Walls and the ground never change, so they need nothing.

## Who plays along

Add a second script `players` to `Game`:

```python title="players.py"
--8<-- "gem_hunt_two/players.py"
```

`hero.network.owner` is the number of the player that a character **belongs to**. That is all it needs: the keys of this player move it, and its camera is the one they look through. Their character moves at once, however slow the connection is; the server does the same steps and corrects them if something was different there. When the player leaves, the character is removed.

## The guard

There may be several players to look for now. Replace `guard.py`:

```python title="guard.py"
--8<-- "gem_hunt_two/guard.py"
```

It no longer starts the level again, which would be unfair to the others. Whoever is caught goes back to the start, and this script decides that: it runs on the server.

## A first menu

1. Add a *Panel* `First menu`, in the middle and with its contents *In a column*, as you did for the pause menu.
2. Put onto it: the buttons `Alone`, `Host` and `Join`, a *Text field* `Address` with the text `127.0.0.1`, and a *Text* `Status` without a text.
3. Give the panel a new script `together`:

```python title="together.py"
--8<-- "gem_hunt_two/together.py"
```

The menu has no *Network* component, so everybody has a menu of their own.

The pause menu needs a small change, as the others don't wait:

```python title="pause_menu.py" hl_lines="14 15"
--8<-- "gem_hunt_two/pause_menu.py"
```

## Trying it out

You don't need a second computer:

1. Save the scene and press **Play**.
2. Open *View > Multiplayer* and press **Add a player in a window**. It opens your game once more, which joins at once.
3. Click into one of the two windows to play as its player.

![The game in the editor with both players, and the Multiplayer window](../img/two-players.webp){ width="1600" height="900" }

**Slower by** and **Lost** make the connection worse on purpose. With 50 ms, it is about as between two homes. Your own character still has to follow the keys at once.

## With a friend

[Build the game](6-build.md) and give it to your friend, whole and with the same *Version*. One of you presses *Host a game*, the other types the address and presses *Join a game*. In the same home network that is all. Over the internet, the router of the host has to pass on the port; see [playing together](../guides/multiplayer.md#over-the-internet).

## A test for it

A [game test](../guides/testing.md) can play with several players, too. Here, Ben joins and takes a gem, and the first player has to see it:

```json
{
  "about": "Two players collect gems for the same score",
  "scene": "scenes/Main.scene",
  "players": ["Ben"],
  "delay": 40,
  "steps": [
    {"player": "Ben", "until": {"entity": "Hero 2", "exists": true}, "seconds": 3},
    {"player": "Ben", "move": [1, 0], "until": {"entity": "Hero 2", "property": "position", "atLeast": [6.9, 0, 0]}, "seconds": 3},
    {"player": "Ben", "move": [0, -1], "until": {"entity": "Score", "property": "ui.text", "contains": "1 / 5"}, "seconds": 4},
    {"expect": {"entity": "Score", "property": "ui.text", "contains": "1 / 5"}}
  ]
}
```
