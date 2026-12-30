# Animation

A `.glb` or `.gltf` model with clips gets an *Animation* component. Choose a clip in the Inspector; the button beside it previews it without playing the game.

## Characters

*Set up walking* in the Inspector makes everything a character needs from clips with names such as *Idle*, *Walk*, *Run* and *Jump*. It measures how fast the feet push the ground, so that they don't slide. Models that become a *Player* or *Navigator* get this by themselves.

**Clips from other files**: drop a file onto the model, or use *Add clips from a file…*. Bones are matched by their names, including those of Mixamo.

## States

*View > Animation* opens the editor for the selected character. The boxes are **states**, each of which plays a clip. The arrows are **transitions**: when one state leads to another.

![States, a blend by speed, and the timeline with an event](../img/animation-editor.webp){ width="1382" height="592" }

- **Add a state**: right-click an empty place and choose a clip. The one with the green arrow is played first.
- **Connect two**: drag the dot at the right edge of a state to the other one. Then add conditions on the right, such as *speed is above 0.1*, or tick *After* to go on when the clip has ended.
- **Look at it**: click a state or an arrow, and the character shows it at once, without playing the game.
- The mouse wheel zooms, and dragging an empty place moves the picture.

While the game runs, the window shows which state is played right now, and the values of all parameters.

**Parameters**, on the left, are the numbers and switches that conditions ask for. Some fill themselves, such as the speed or whether it is on the ground. Scripts set the others.

## Blending

A state can mix several clips: from standing to walking to running, by speed. Choose *Blend clips by parameters* as what it plays, and the parameter.

The line below the states shows where each clip is. Click into it to try a speed out, and drag a clip to where it fits. With a second parameter it becomes a plane, for example to walk sideways as well.

## Events

The timeline at the bottom belongs to the clip that is shown. A double-click adds an event at that time; drag it to where the foot touches the ground, and give it a name. When the clip gets there, scripts and sounds hear of it, such as for [footsteps](../scripting/recipes.md#footsteps).

## Layers and IK

- **Layers** play on top of each other: wave with one arm while walking.
- **IK** lets a hand reach for an object, the head look at something, or feet stand properly on stairs.

## Scripts

```python
self.entity.play("Dance_Loop")              # a clip or state
self.entity.set_parameter("angry", 1)       # lets transitions decide
if self.entity.playing() == "Dance_Loop":
    print("still dancing")
```

To put a sword into a hand, make it a child of the character and add the *Bone* component. `entity.bone_position("DEF-hand.R")` tells where a bone is.
