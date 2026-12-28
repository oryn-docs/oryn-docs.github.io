# Sound

Drag a `.wav`, `.ogg`, `.mp3` or `.flac` file from the Assets panel into the scene, or add a *Sound* component to an object. A double-click on a file plays it.

## When it plays

From the start of the game, when something hits the object (louder if harder), when something enters its area, with an event of its animation, or only when a script says so.

## Where it is heard

*In the world* makes it quieter with distance: full volume up to one distance, silent at its range. Both are shown as circles. Without it, the sound is heard everywhere, such as music. The game is heard from the camera, or from an object with a *Listener*.

## Volumes

*View > Sound Mixer* has the volumes of everything and of groups: *Music*, *Effects*, *Speech*, or your own. Scripts can change and fade them:

```python
game.set_volume("Music", 0.3, fade=2)
```

What the player wants comes on top of that. There are [settings](settings.md) for it, with sliders that work without a script.

## Scripts

```python
self.entity.play_sound()                       # its Sound component
self.entity.stop_sound(fade=1)
game.play_sound("../sounds/chime.wav")          # without an object; relative to the script
hum = game.play_sound("../sounds/hum.ogg", loop=True, position=(0, 1, 0), range=15)
game.stop_sound(hum)
```
