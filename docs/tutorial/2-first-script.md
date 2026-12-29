---
description: A gem that turns and can be collected.
---

# 2. Your first script

## Make a gem

Add a *Sphere* and set it up in the Inspector:

- *Name*: `Gem 1`, *Position*: 0, 1, −4, *Scale*: 0.45, 0.6, 0.45
- *Material*: a bright colour, a low *Roughness*, and some *Glow*
- *Physics*: *Body* **Trigger**. A trigger doesn't stop anything; it reports what comes in

![The gem is selected; the Inspector shows its values](../img/first-gem.webp){ width="1080" height="816" }

## Write the script

With the gem selected, choose *Add component > Scripts*, then *New script…*. Type `gem` and press *Create*.

![New script asks for a name](../img/new-script.webp){ width="340" height="368" }

The file `assets/scripts/gem.py` opens in the program that you use for such files. Replace what is in it:

```python title="gem.py"
--8<-- "gem_hunt/gem_first.py"
```

What happens here:

- A script is **one class** that derives from `Script`. The engine makes an object of it for each entity that uses it; `self.entity` is that entity.
- `turn_speed` is a **value for the Inspector**, and its comment becomes the explanation there. Each gem can have its own.
- `update` is called **in every frame**. `dt` is the time since the last one, so the gem turns equally fast on every computer.
- `on_trigger_enter` is called when something comes into the gem. `event.other` is what came in, and only a player has a `player` component. Without this check, a rolling ball could collect gems.

The sound comes with the engine: copy `assets/sounds/chime.wav` from its folder to `assets/sounds/` in your project. File names in scripts start from the folder of the script.

## Try it

Save the file, press ++ctrl+p++ and run into the gem.

Now keep the game running, change `90.0` to `400.0` in the script and save. The game goes on with the new code at once.

*View > Game Events* shows what happened, with everything that scripts `print`.

![Game Events lists: Player 1 enters Gem 1, Gem 1 was destroyed, Plays chime.wav](../img/game-events.webp){ width="634" height="460" }

## More gems

Select the gem and press ++ctrl+d++ four times. The copies have the same script. Put them at:

| Gem 2 | Gem 3 | Gem 4 | Gem 5 |
|---|---|---|---|
| −7, 1, −7.5 | 7.5, 1, 2 | −7, 1, 6 | 4, 1, −7.5 |

??? question "Nothing happens?"
    - Is *Body* set to **Trigger**, not *Static* or *Dynamic*?
    - Is there a red message at the bottom? It names the file and line of a mistake; see [finding mistakes](../scripting/debugging.md).

[Next: score and door](3-score-and-door.md){ .md-button .md-button--primary }
