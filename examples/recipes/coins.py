from oryn import Script, game


class Coins(Script):
    """Counts across all levels, and is part of saved games."""
    def start(self):
        game.data["levels"] = game.data.get("levels", 0) + 1
        print("Levels played:", game.data["levels"])
