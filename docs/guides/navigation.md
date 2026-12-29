---
description: Characters that find their way by themselves.
---

# Characters that walk

A *Navigator* finds its way by itself: around walls, up stairs, and past other characters. Add it to a model that can walk, and its animations are set up as well.

```python
enemy.go_to((4, 0, -10))                 # False if there is no way; then as near as possible
enemy.navigator.target = player          # follow someone
enemy.stop()
```

`on_arrive` is called when it is there. If `event.text == "unreachable"`, it is only as near as it can be.

## Where it can walk

*View > Walkable Ground* shows it in blue. The ground is the floor and everything with a *Static* body. Under *Environment > Walkable Ground*, set the size of your characters and how steep and high they can climb.

![Walkable ground in blue](../img/walkable.webp){ width="990" height="592" }

When a static object moves, such as a door, the ground around it is worked out again while the game runs.

```python
place = game.random_walkable(self.entity.position, 10)       # somewhere within 10 m, or None
corners = game.find_path(self.entity.position, goal)          # empty if there is no way
```

The [guard](../tutorial/4-guard.md) of the tutorial wanders, sees and chases.
