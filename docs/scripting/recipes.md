---
description: Complete scripts to copy, such as a lift, a torch and a health bar.
---

# Recipes

Complete scripts to copy. All of them have been run in the engine as they are here.

## Turn around

--8<-- "tabs/spinner.md"

## Lift or moving platform

For a *Static* body.

--8<-- "tabs/lift.md"

## Door on a hinge

The script belongs on a trigger area, with the door beneath it in the hierarchy. The door needs *Physics* with *Body* *Dynamic*, and a *Joint*: *Hinge*, *Anchor* −0.5, 0, 0 (its edge) and *Axis* 0, 1, 0.

--8<-- "tabs/hinged_door.md"

## Throw balls

--8<-- "tabs/launcher.md"

## Torch

--8<-- "tabs/torch.md"

## Crate that breaks

`burst` also works right before the object is destroyed: the smoke lives on.

--8<-- "tabs/crate.md"

## Health bar

The bar is made by the script, so there is nothing to set up. Other scripts can call `hurt(10)`.

--8<-- "tabs/health_bar.md"

## Footsteps

For the player. The animation needs events named `step`: *View > Animation* adds them to a clip. `scenes/character.scene` of the engine has them.

--8<-- "tabs/footsteps.md"

## Short cutscene

Turn off *On its own* for the camera, so that it is only used when the script says so.

--8<-- "tabs/cutscene.md"

## A gem, a guard, a pause menu

These are parts of the [tutorial](../tutorial/index.md).
