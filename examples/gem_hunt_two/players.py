from oryn import Script, game


class Players(Script):
    """Gives everybody who plays a character. Belongs on the object Game, which has a Network component."""

    def start(self):
        self.heroes = []
        if game.network.state == "off":
            self.bring(0)  # somebody plays alone
        for player in game.network.players:
            self.bring(player.id)

    def bring(self, player):
        hero = game.place("../prefabs/Hero.prefab", (player * 1.5, 1, 7))
        hero.network.owner = player
        self.heroes.append(hero)

    def on_connected(self, event):
        for hero in self.heroes:  # whoever played alone hosts from now on
            hero.network.owner = event.player

    def on_player_join(self, event):
        self.bring(event.player)

    def on_player_leave(self, event):
        self.heroes = [h for h in self.heroes if h.owner != event.player]
