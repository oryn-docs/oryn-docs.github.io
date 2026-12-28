from oryn import Script, game


class SettingsButton(Script):
    """Belongs on a button. Opens the settings menu, which closes itself."""

    def start(self):
        self.menu = game.find("Settings Menu")
        self.menu.ui.visible = False

    def on_click(self, event):
        self.menu.ui.visible = True
