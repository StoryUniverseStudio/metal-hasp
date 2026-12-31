# Metal hasp

One adjustable hinged hasp for Blender, for chests, boxes and doors. The loop on its back drops into a lock, and a bolt slides through it to hold the lid shut.

![A hasp lifted off its lock, showing the slot its loop drops into](images/preview.jpg)

- **It really works:** one setting lifts it, and the loop swings clear of a matching [Metal lock](https://github.com/StoryUniverseStudio/metal-lock)
- **Built from other parts:** a [Metal hinge](https://github.com/StoryUniverseStudio/metal-hinge), a [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) for the loop and a [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) for the rivet. The adjustable file links to them, so it needs their folders beside this one. The finished shapes work on their own
- **Real geometry:** hammer marks, worn edges and rust pits are modelled, not painted on
- **Three detail levels:** for 4K close-ups, normal shots and backgrounds
- **CC0:** free for anything, with no credit needed

## Quick start

The adjustable file links to [Metal hinge](https://github.com/StoryUniverseStudio/metal-hinge), [Metal bar](https://github.com/StoryUniverseStudio/metal-bar) and [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener). This gets everything, at the right versions:

```
git clone https://github.com/StoryUniverseStudio/asset-format
git clone https://github.com/StoryUniverseStudio/metal-hasp
python3 asset-format/asset_tool.py fetch metal-hasp
```

1. **For an adjustable one,** open `Metal hasp.blend`, or append the **Metal hasp** object to your scene. Select it and change the settings in its Geometry Nodes modifier.
2. **For a common size,** use the settings under [Common sizes](#common-sizes).
3. Replace the placeholder **Metal** material with [Forged iron](https://github.com/StoryUniverseStudio/forged-iron), which is what the pictures here show, or with your own.

The origin is the middle of the pin, which runs along Y. The fixed leaf lies along -X. The surface it is fixed to is at Z = -(Pin width x 0.535 + Thickness), which is -5.7 mm at the default size. Made and tested in Blender 5.3. Older versions haven't been tested.

![Four hasps. One is turned over to show its loop](images/kinds.jpg)

## Fitting it to a lock

![The hasp closed over its lock](images/closed.jpg)

[Metal lock](https://github.com/StoryUniverseStudio/metal-lock) 1.1.0 or later has a matching slot and bolt:

1. Turn on **Hasp slot** and **Hasp bolt** on the lock.
2. Line up the middle of the slot with the loop. That is **Loop position** from the pin.
3. Set back the lock plate about 4 mm behind the hasp, so the default loop reaches far enough in. On a chest, a lid that overhangs by 6 mm does this.
4. Cut a space in the wood with the lock's **Pocket cutter**.

The default sizes fit each other. For other sizes, the slot should be about 6.5 mm longer than the loop and its bar together, because the loop swings out in an arc.

**To open it,** set the lock's **Locked** to 0, then raise **Open**. Lift the hasp before you open the lid.

## Settings

| Setting | What it does |
|---|---|
| Open | 0 is closed, and 255 degrees is folded right back |
| Corner | 90 degrees folds over an edge, like a chest lid. 180 lies flat, like a door |
| Width, Thickness, Edge radius | Both leaves |
| Knuckles, Pin width | The hinge |
| Fixed length, Fixed end, Tip length | The leaf that is nailed down |
| Holes, Hole size, Hole margin | Nail holes in the fixed leaf |
| Swinging length, Swinging end, Taper | The leaf that lifts |
| Loop | Turns the loop on or off |
| Loop position, length, depth and width | Its place and size |
| Rivet, Rivet size | The rivet over the loop, which you lift it by |
| Seed | A different one for each number |
| Unevenness, Hammer marks, Edge wear | From machine-made to hand-forged |
| Pitting | Small rust pits. Hero only |
| Metal | The material |
| Detail | Hero, Standard or Background |

This is the kind that drops into a lock. It has no slot for a padlock.

## Common sizes

These are settings, not finished files. Each one is under `presets` in [asset.json](asset.json), so you can set the same numbers yourself, or have a finished shape made. For that you need [Asset format](https://github.com/StoryUniverseStudio/asset-format) in a folder beside this one:

```
blender -b --factory-startup --python-exit-code 1 -P ../asset-format/compile.py -- asset.json --library .. --make "chest-hasp-200:Hero"
```

| Hasp | Fits | Width |
|---|---|---|
| Chest hasp 200 | Over the edge of a lid | 33 mm |
| Door hasp 220 | Flat | 33 mm |
| Box hasp 90 | Over the edge of a small lid | 18 mm |

These are fixed closed, so use the adjustable hasp for anything that moves. Nails aren't included, but [Metal fastener](https://github.com/StoryUniverseStudio/metal-fastener) has some that fit.

Names, sizes and origins match at every level, so you can swap one level for another.

## Detail levels

![Hero on the left, Standard in the middle, Background on the right, with no holes](images/detail-levels.jpg)

| Level | Faces on Chest hasp 200 |
||---|---|
| Hero | About 49,000 |
| Standard | About 3,400 |
| Background | 334 |

![Close-up at Hero detail](images/close-up.jpg)

## Using your own metal

- The UV map is called `UVMap`. One UV unit is 1 metre.
- Two point attributes, from 0 to 1, are there for your material to use: `wear` for rubbed edges and `cavity` for rust pits.

## Changing the design

You don't need any scripts to use this. The one that makes the Blender file is in [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring), with those for our other assets.

Notes for AI agents are in [AGENTS.md](AGENTS.md). The version and other details are in [asset.json](asset.json), in a [format](https://github.com/StoryUniverseStudio/asset-format) that programs can read.

## Textures

None are included. The pictures use [Forged iron](https://github.com/StoryUniverseStudio/forged-iron) and [Oak wood](https://github.com/StoryUniverseStudio/wood-oak), made from the textures below with their colours adjusted. The boards are [Wooden boards](https://github.com/StoryUniverseStudio/wooden-board), the lock is a [Metal lock](https://github.com/StoryUniverseStudio/metal-lock) and the nails are [Metal fasteners](https://github.com/StoryUniverseStudio/metal-fastener).

All textures were made by [ambientCG](https://ambientcg.com/) and released under CC0. No credit is required, but they deserve it.

| Used for | Texture | Original | Also listed at | Download used |
|---|---|---|---|---|
| Iron, in the pictures | Metal 021 | [ambientCG](https://ambientcg.com/a/Metal021) | [CC0 Textures](https://cc0-textures.com/t/cc0t-metal-021) | [8K JPG](https://ambientcg.com/get?file=Metal021_8K-JPG.zip) |
| Oak, in the pictures of it on wood | Wood 049 | [ambientCG](https://ambientcg.com/a/Wood049) | [CC0 Textures](https://cc0-textures.com/t/cc0t-wood-049) | [8K JPG](https://ambientcg.com/get?file=Wood049_8K-JPG.zip) |
| Oak ends, in the pictures of it on wood | Tree End 003 | [ambientCG](https://ambientcg.com/a/TreeEnd003) | [CC0 Textures](https://cc0-textures.com/t/cc0t-tree-end-003) | [4K JPG](https://ambientcg.com/get?file=TreeEnd003_4K-JPG.zip) |

See [ambientCG's licence page](https://docs.ambientcg.com/license/) for their terms.

## Made with AI assistance

This was made with AI assistance, using **Claude Opus 5.6** by [Anthropic](https://www.anthropic.com/) (model ID `claude-opus-5-6`) in [Claude Code](https://claude.com/claude-code).

- **What the AI did:** wrote the Blender Python scripts that generate the models and materials, chose the textures, rendered the previews and wrote this readme.
- **What a person did:** directed the work, set the quality target and reviewed the results.
- **What isn't from this process:** the texture images, which are ambientCG's work, as credited above.

## Licence

[CC0 1.0 Universal](https://creativecommons.org/publicdomain/zero/1.0/). You can copy, change and use this for anything, including commercial work, without asking or giving credit. The full text is in [LICENSE](LICENSE).

## Versions

- **1.2.0:** finished files are no longer stored here. Their settings are under `presets` in `asset.json`, and [Asset format](https://github.com/StoryUniverseStudio/asset-format) makes them. The script has moved to [Asset authoring](https://github.com/StoryUniverseStudio/asset-authoring). The adjustable file is the same
- **1.1.0:** the adjustable file links to its parts instead of holding copies, so it needs their folders beside it. The shapes and settings are the same
- **1.0.2:** adds tags and a thumbnail to asset.json. The Blender files are the same
- **1.0.1:** adds asset.json, which lists the version and what this needs
- **1.0.0:** first version
