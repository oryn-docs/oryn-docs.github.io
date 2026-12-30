---
description: "Bringing 3D models into Oryn: which files work, adding a model as one object or in parts, pictures it uses, and changing it in Blender while the editor is open."
---

# Models from files

Put a model into the project's `assets` folder, or drag it from the Explorer into the editor. Then drag it from the *Assets* panel to where it should stand.

| | |
|---|---|
| **`.glb`, `.gltf`** | The best choice. Blender and most other programs export it, with materials, skeletons and [clips](animation.md) |
| **`.obj`** | Shape and simple materials only |

Pictures can be PNG, JPEG, WebP, TGA, BMP, HDR or KTX2, inside a `.glb` or beside it.

## One object, or its parts

A model normally becomes **one object**, which is what you want for a crate, a tree or a character. A house is different: its door should open, and a chair should be somewhere else.

Right-click the file and choose **Add to scene in parts**, or hold ++ctrl++ while dragging it into the scene.

![A house in parts, with its door open](../img/model-parts.webp){ width="2000" height="1125" }

Every part is now an object of its own, where it was in the file and with the name it had there. You can move, change and delete them one by one. All of them hang below one object, which moves the whole.

- **Doors turn around their hinge.** If the origin of a part isn't in its middle, it gets a parent at that point: here *Door*, with *Door mesh* below. Rotate the parent. In Blender, set the origin of the door to its hinge.
- **Equal parts are loaded once.** Three chairs that share a mesh in the file need the memory of one.
- **They stand still**, and collide exactly as they look. Under *Physics*, you can make one of them movable.
- Models with bones, such as characters, only work as one object. Clips are left out when a model is added in parts.

Add this script to *Door*, not to *Door mesh*, and the door opens for the player:

--8<-- "tabs/house_door.md"

## Changing a model

Export it again to the same file. The editor notices, and all objects that use it change at once, also those made of its parts. If a part got another name, the editor says so and keeps the old one until you close it.

To rename the file itself, use the editor, so that everything that uses it [is corrected](projects.md#renaming-and-moving-files).

## For agents

`add_model_parts` adds a file in parts. A single part can be used wherever a model can, as `house.glb#Door`.
