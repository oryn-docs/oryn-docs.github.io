# Playing together

Up to 16 players can meet in one game.

!!! note "Still growing"
    Players can connect and see who is there. Sharing objects and movement between them comes next.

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
