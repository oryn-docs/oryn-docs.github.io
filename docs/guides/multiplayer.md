---
description: Hosting, joining, characters of players, shared objects, functions on other computers, messages, and dedicated servers.
---

# Playing together

Up to 16 players can meet in one game.

The [tutorial](../tutorial/7-two-players.md) turns the gem hunt into a game for two, step by step. This page explains what is behind it.

One computer decides what happens: **the server**. That is whoever hosts, or a program on which nobody plays. The others tell it what their players do, and show what it tells them.

## How players connect

*View > Project > Multiplayer* turns it on. Your project decides which way it uses:

| | |
|---|---|
| Off | The game opens no connection. This is how projects start |
| Peer-to-peer | Players connect directly, and one of them hosts. Nothing else is needed, but the game ends when the host leaves |
| Dedicated servers | Players join a server on which nobody plays. It goes on when players leave, but somebody has to run it |
| Both | Players can host, and there can be servers, too |

*Version* is that of your game. Only players with the same one can play together, so change it whenever you give out a new version.

## In scripts

```python
from oryn import Script, game

class Lobby(Script):
    def on_click(self, event):
        if event.name == "Host":
            game.network.host("Ada")
        elif event.name == "Join":
            game.network.join("192.168.1.20", "Ben")

    def on_connected(self, event):
        print("Here are", [p.name for p in game.network.players])

    def on_disconnected(self, event):
        print(event.text)   # why, such as "The game is full"

    def on_player_join(self, event):
        print(event.name, "is here")
```

- `join()` takes a moment. Afterwards, every script hears `on_connected` or `on_disconnected`.
- `game.network.is_server` is true on the computer that decides what happens. Without a connection, that is always this one.
- The connection stays when the scene changes.

## Shared objects

A door, a ball or an enemy should be the same for everybody. Select it, then *Add component > Network*. The server now decides about it, and the others see what happens there:

- where it moves, turned and scaled; bodies fall and roll on the server only
- its animations
- changes of its components, such as another colour or a light that goes off
- its sounds and bursts of particles, if a script on the server starts them
- that a script on the server creates or destroys it

The same goes for everything beneath it in the hierarchy. [Time of day, fog and the rest of the environment](sky.md#playing-together) are those of the server without adding anything.

Whoever joins later gets everything as it is at that moment. The others see it a tenth of a second late, but smooth, and their own characters can bump into it.

```python
from oryn import Script, game

class Rain(Script):
    def start(self):
        game.every(2, self.drop)

    def drop(self):
        if game.network.is_server:
            ball = game.spawn("Sphere", (0, 8, 0), scale=0.5, network={})
            game.after(10, ball.destroy)      # is gone for everybody
```

### Its scripts

Scripts of a shared object, and of what is beneath it, run **on the server only**. Otherwise, every computer would open the door by itself. Two lines in the class change what the others get:

```python
from oryn import Script, game

class Boss(Script):
    shared = ("health",)     # the same for everybody
    everywhere = True        # also runs on the other computers

    health = 100

    def on_collision(self, event):
        if game.network.is_server and event.speed > 5:
            self.health -= 10
            if self.health <= 0:
                self.entity.destroy()
```

- `shared` lists attributes that reach everybody: numbers, texts, `Vec3`, objects, and lists and dicts of them. Any script can read them, such as one that shows `game.find("Boss").get_script("Boss").health`.
- `everywhere` is for what each computer can do by itself, such as an effect. Ask `game.network.is_server` before anything that counts.

## Characters of players

A shared object can belong to a player. Give each one who comes a character:

```python
from oryn import Script, game

class Players(Script):
    def on_player_join(self, event):
        hero = game.place("../prefabs/Hero.prefab", (0, 1, 0))
        hero.network.owner = event.player
```

The prefab needs the components *Player* and *Network*, and a camera beneath it. Everything else happens by itself:

- The keys of this player move it, and **it moves at once** on their screen, however long messages take. The server does the same steps, and what happens there counts. If it was different, the character is corrected smoothly.
- They look through its camera. The cameras of other players are ignored.
- Everybody else sees it move with its animations.
- When the player leaves, it is removed. With *Stays* in the component, it belongs to the server again instead.

This script has to run on the server only, so its object has a *Network* component, too. Whoever hosts plays as well, and gets `on_connected` instead of `on_player_join`; the [tutorial](../tutorial/7-two-players.md#who-plays-along) has the whole script.

A script asks `entity.owner` for the number of the player, and `entity.mine` whether that is the one at this computer.

### What players do

`input` is for the keys of this computer. In a script that runs on the server, use `self.entity.input` instead: it is what the player does to whom the object belongs.

```python
from oryn import Script, game

class Blaster(Script):
    def update(self, dt):
        if self.entity.input.pressed("Fire"):
            aim = self.entity.input.aim     # where this player looks
            hit = game.raycast(self.entity.position, aim, 50, ignored=self.entity)
            self.entity.burst(20)           # seen by everybody
            if hit and hit.entity and hit.entity.player:
                print(self.entity.name, "has hit", hit.entity.name)
```

Without a connection, it is the same as `input`, so the script also works for one player.

!!! note "What is not predicted"
    Only characters with a *Player* component move without delay. Vehicles, thrown things and whatever else belongs to a player follow the server. A hit counts where the others are on the server, which is a moment ahead of what a player with a slow connection sees.

## Functions on another computer

A line above a function says where it runs:

```python
from oryn import Script, game, on_everybody, on_owner, on_server

class Hero(Script):
    coins = 0

    @on_server
    def buy(self, item):               # a menu of the player calls it
        if item == "sword" and self.coins >= 10:
            self.coins -= 10
            self.cheer(item)
            self.tell("Yours!")

    @on_everybody
    def cheer(self, item):             # the server calls it
        self.entity.burst(30)

    @on_owner
    def tell(self, text):              # likewise
        game.find("Note").ui.text = text
```

| | Who calls | Where it runs |
|---|---|---|
| `@on_server` | The player that the object belongs to, or the server | On the server |
| `@on_server(anybody=True)` | Every player | On the server; `game.network.caller` says who it was |
| `@on_everybody` | The server | On all computers |
| `@on_owner` | The server | At the player that the object belongs to |

The menu of a player calls it as usual: `game.find("Hero 2").get_script("Hero").buy("sword")`. Nothing comes back, as the answer would take too long. Without a connection, these are ordinary functions.

## Sounds and effects

`burst()`, `play_sound()` and `game.play_sound()` reach everybody if the script only runs on the server, and otherwise only happen here. `everybody=True` or `False` decides it yourself. Whoever joins later doesn't hear sounds that have started before.

## The scene

Everybody is in the scene of the server. `game.load_scene()` on the server takes all players along; the others cannot change it.

## Messages

`send()` calls `on_message` in all scripts on the other side. Players can only tell the server; the server tells everybody, or one player with `to=`. This way, one computer decides, and nobody can take a gem that is already gone. Here with a dedicated server:

```python
from oryn import Script, game

class Gems(Script):
    def start(self):
        self.left = {1, 2, 3}      # only counts on the server

    def on_trigger_enter(self, event):
        if event.other and event.other.player:
            game.network.send("take", 2)

    def on_message(self, event):
        if event.name == "take" and game.network.is_server:
            if event.data in (1, 2, 3) and event.data in self.left:
                self.left.remove(event.data)
                game.network.send("taken", {"gem": event.data, "by": event.player})
        elif event.name == "taken":
            print("Gem", event.data["gem"], "belongs to player", event.data["by"])
```

- Data can be numbers, texts, `Vec3`, lists and dicts.
- For positions, use `fast=True` about 20 times per second. Some get lost, which doesn't matter, as the next one is on its way.
- The sender doesn't get its own message.
- `game.network.open = False` on the server lets nobody else in, such as while a round is on.

!!! warning "Don't believe everything"
    On the server, check what players say: a changed game could send anything. The engine makes sure that messages can be read, that nobody moves the characters of others or faster than time passes, and that players only call what `@on_server` allows. Whether somebody has the coins is up to you. `game.network.remove(player)` ends the connection of a cheater.

## Trying it out

Save the scene, press **Play** and open *View > Multiplayer*:

![The Multiplayer window](../img/multiplayer.webp){ width="421" height="322" }

- **Add a player in a window** opens the game once more, which joins yours. Click into a window to play as its player. All of them close when you stop.
- **Slower by** and **Lost** make the connection worse on purpose. Between homes, 30 to 50 ms each way are usual, and hardly anything gets lost. Try 150 ms, too.
- An [agent](agents.md) can add players as well, which it controls itself.

A [game test](testing.md#with-several-players) can do the same by itself. And `OrynPlayer.exe "My Game.oryn" --join 127.0.0.1 --name Ben` joins at once from a terminal; `--delay 50 --loss 2` make its connection worse.

## A dedicated server

In *View > Project*, **Build server** makes a program of its own in `build/<name> Server`. It is there when *Multiplayer* is *Dedicated servers* or *Both*.

- Copy the whole folder to the computer that shall be the server, and start `<name> Server.exe`. A console window shows who comes and goes; closing it ends the server.
- It needs no graphics card or sound, and leaves out the textures and skies of your scenes, which makes it smaller.
- To use another port than that of the project:

```powershell
& ".\My Game Server.exe" --port 7778
```

While you are still working on the game, `OrynPlayer.exe "My Game.oryn" --server` does the same without a build. With `--local`, only this computer can join, so the firewall has nothing to ask. Whenever the game changes, build both again.

## Over the internet

- In the same home network, the address of the other computer is enough. Windows may ask once whether the game may use the network.
- Over the internet, the router of whoever hosts has to pass on the port, 7777 (UDP) unless you change it.
- Connections are encrypted. But nothing proves who the server is, so don't send passwords.
