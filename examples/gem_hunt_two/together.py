from oryn import Script, game


class Together(Script):
    """Belongs on the panel of the first menu, with the buttons Alone, Host and Join, the text field Address and the text Status."""

    def start(self):
        self.entity.ui.visible = game.network.state == "off"

    def on_click(self, event):
        if event.name == "Alone":
            self.entity.ui.visible = False
        elif event.name == "Host":
            self.attempt(game.network.host)
        elif event.name == "Join":
            self.attempt(game.network.join, game.find("Address").ui.text)

    def attempt(self, function, *arguments):
        try:
            function(*arguments)
        except RuntimeError as problem:
            game.find("Status").ui.text = str(problem)

    def on_connected(self, event):
        self.entity.ui.visible = False

    def on_disconnected(self, event):
        self.entity.ui.visible = True
        game.find("Status").ui.text = event.text
