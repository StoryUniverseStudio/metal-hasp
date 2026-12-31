# Metal hasp: notes for AI agents

One adjustable hinged hasp with a loop on its back. It holds no shape code of its own: it places one `Metal hinge`, one `Metal bar` for the loop and one `Metal fastener` for the rivet. It's made for Blender only, with geometry nodes. `README.md` explains every setting to people.

**Read the [shared guide](https://github.com/StoryUniverseStudio/asset-format/blob/main/AGENT_GUIDE.md) first.** It covers getting, linking, changing and releasing any of our assets. This file covers only what is special about this one.

## Files

| File | What it is |
|---|---|
| `Metal hasp.blend` | The adjustable model. The node group is called `Metal hasp` |
| `asset.json` | The version, the common sizes, and which other repositories the file links to |

## Use it from Python

```python
import bpy

with bpy.data.libraries.load("Metal hasp.blend", link=False) as (src, dst):
    dst.node_groups = ["Metal hasp"]
group = dst.node_groups[0]
obj = bpy.data.objects.new("My piece", bpy.data.meshes.new("My piece"))
bpy.context.scene.collection.objects.link(obj)
mod = obj.modifiers.new("Metal hasp", "NODES")
mod.node_group = group
ids = {s.name: s.identifier for s in group.interface.items_tree
       if s.item_type == "SOCKET" and s.in_out == "INPUT"}
settings = {"Open": 1.0, "Swinging length": 0.08, "Swinging end": "Leaf"}
for name, value in settings.items():
    getattr(mod.properties.inputs, ids[name]).value = value
```

- Set values through `modifier.properties.inputs`, as above. In Blender 5.3 the older `modifier["Socket_2"]` way fails.
- Find inputs by name, not number. The numbers can change between versions.
- Units are metres, and angles are radians.

## What to rely on

- **Origin:** the middle of the pin, which runs along Y. The fixed leaf lies along -X and never moves. With Corner at 90 degrees, the closed swinging leaf hangs along -Z and its loop points towards -X, into the lock.
- **The surface the fixed leaf is on** is at Z = -(Pin width x 0.535 + Thickness).
- **Materials:** one slot, `Metal`. The files hold plain placeholders on purpose. The shape never includes a finish. [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) is made to go with it.
- **UVs:** `UVMap`, where 1 unit is 1 metre.
- **Detail levels:** Hero, Standard and Background share the same names, sizes and origins, so they can be swapped.
- **Attributes:** `wear` for rubbed edges and `cavity` for rust pits, both on points.
- **Open and Corner** are in radians. The nested hinge's Angle is Corner + Open.
- **Keep Open at 255 degrees or less.** Past that, the leaf goes through the nails on the fixed leaf.
- **It fits [metal-lock](https://github.com/StoryUniverseStudio/metal-lock)** 1.1.0 or later at the default sizes. The loop swings out in an arc, so the slot is 6.5 mm longer than the loop. If you change either, check the overlap at 7 to 10 degrees open, where it is tightest.
- **The loop and rivet** are separate closed surfaces that sink into the leaf. They are not welded to it.
- **Background has no holes.**
- **The parts inside are linked, not copied.** `Metal hasp.blend` links to [Metal hinge](https://github.com/StoryUniverseStudio/metal-hinge), [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener), so keep their folders beside this one. A file that appends it gets the same links.

## Change it

The script is `metal-hasp/make.py` in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). Change it there, make the Blender file again with its `build.py`, then follow the shared guide. Common sizes are `presets` in `asset.json`. Look at it close up and from a few metres away, at all three detail levels.
