# 6. Building the game

Save the scene, then choose *File > Build Game*.

![The Project window with name, first scene, window size and the Build button](../img/project.webp){ width="480" height="724" }

- *Name* is also the name of the program and its window.
- *Icon*, *Version* and *Author* are what Windows shows about it. You can leave them empty.
- *Starts with* is the first scene.
- *Full screen*, or the size of the window.

Press *Build*. A moment later there is a folder `build/Gem Hunt` in your project, with `Gem Hunt.exe` in it. *Play it* starts it, *Show the folder* opens the folder.

**The whole folder is the game.** Put it into a zip file and give it to someone. They need Windows and a graphics card that supports Vulkan 1.3, but nothing has to be installed. It is about 30 MB, half of which is Python.

!!! warning "Scripts can be read"
    Scripts are in the finished game as readable files. Don't put passwords into them.

## Where to go from here

- **Friends who play along**: [playing by two](7-two-players.md).
- **More levels**: save the scene under another name with *Save As*, change it, and go there with `game.load_scene("Level 2")`. See [levels and saved games](../scripting/saving.md).
- **Footsteps, a torch, a lift**: see [recipes](../scripting/recipes.md).
- **Sounds and music**: see [sound](../guides/sound.md).
- **What else is there**: the [reference](../scripting/api/index.md).
