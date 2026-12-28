# Animation

A `.glb` or `.gltf` model with clips gets an *Animation* component. Choose a clip in the Inspector; the button beside it previews it without playing the game.

## Characters

*Set up walking* in the Inspector makes everything a character needs from clips with names such as *Idle*, *Walk*, *Run* and *Jump*. It measures how fast the feet push the ground, so that they don't slide. Models that become a *Player* or *Navigator* get this by themselves.

**Clips from other files**: drop a file onto the model, or use *Add clips from a file…*. Bones are matched by their names, including those of Mixamo.

## States

*View > Animation* shows how it works inside:

- **States** play a clip, or blend several by a number, such as from walking to running by speed.
- **Transitions** fade from one state to another when conditions apply.
- **Parameters** are the numbers and switches that conditions ask for. Some fill themselves, such as the speed or whether it is on the ground.
- **Layers** play on top of each other: wave with one arm while walking.
- **Events** are reported at a certain time of a clip, such as for [footsteps](../scripting/recipes.md#footsteps).
- **IK** lets a hand reach for an object, the head look at something, or feet stand properly on stairs.

## Scripts

```python
self.entity.play("Dance_Loop")              # a clip or state
self.entity.set_parameter("angry", 1)       # lets transitions decide
if self.entity.playing() == "Dance_Loop":
    print("still dancing")
```

To put a sword into a hand, make it a child of the character and add the *Bone* component. `entity.bone_position("DEF-hand.R")` tells where a bone is.
