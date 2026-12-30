---
description: Going to another scene, keeping values between scenes, and saving games.
---

# Levels and saved games

## From level to level

```python
game.load_scene("Level 2")     # in the same folder as the current one
game.load_scene(game.scene)    # start this one again
```

Nothing of the current scene stays, and its scripts end without `on_destroy`. What belongs to the whole game goes into `game.data`, a dictionary that stays:

```python title="coins.py"
--8<-- "recipes/coins.py"
```

## Saving the game

```python
game.save_game("Slot 1")
game.load_game("Slot 1")       # False if there is none
for saved in game.saved_games: # the latest first
    print(saved.name, saved.scene, saved.time)
```

That saves **everything about the running game**: objects, movements, animations, sounds, cameras, timers, `game.data` and the attributes of all scripts. Both happen at the end of the frame.

### What scripts have to know

- **Attributes** can be numbers, texts, `Vec3`, lists, dictionaries, sets, entities, other scripts and methods. What can't be saved, such as an open file, is left out and reported in *Game Events*.
- **Timers and listeners** are saved if they call a method, such as `game.after(3, self.explode)`, but not with a `lambda`.
- **Functions with `yield`** that are waiting [end](time.md#in-saved-games); what `move_to` and `change` do goes on.
- After loading, `on_load` is called instead of `start`.

Volumes, keys and other [settings of the player](../guides/settings.md) are not part of a saved game.

### While making a game

*View > Saved Games* saves and loads by hand. Save right before a difficult place, and try it again and again without walking there.

Finished games keep their saves in `%LOCALAPPDATA%\<name of the game>\saves`.
