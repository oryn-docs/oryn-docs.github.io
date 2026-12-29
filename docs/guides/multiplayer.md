---
description: Hosting, joining, shared objects, messages between scripts, and dedicated servers.
---

# Playing together

Up to 16 players can meet in one game.

!!! note "Still growing"
    Players can connect, share objects and send each other messages. Each player's own character isn't shared by itself yet: tell the others about it with messages.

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
- that a script on the server creates or destroys it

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

What is beneath a shared object only moves along with it. Give it a *Network* component of its own if more should be seen.

### Its scripts

Scripts of a shared object run **on the server only**. Otherwise, every computer would open the door by itself. Two lines in the class change what the others get:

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

### The scene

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
    On the server, check what players say: a changed game could send anything. The engine only makes sure that a message can be read.

## Trying it out

1. Press **Play**, open *View > Multiplayer* and choose **Host**.

    ![The Multiplayer window](../img/multiplayer.webp){ width="421" height="206" }

2. Start the same project with `OrynPlayer.exe "My Game.oryn"`. Its script joins `127.0.0.1`, which is this computer.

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
