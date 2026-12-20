# Cloverfall Isles

**Place file:** `Cloverfall_Isles.rbxlx` — editable Roblox XML place file (not the binary `.rbxl`).

## Open it

1. Open the file in Roblox Studio with **File → Open from File** (or the start page's open-from-file option).
2. Expand **Workspace → Cloverfall Isles** to see the individually named map models. Save a copy before editing if you want to preserve the original. Publishing is optional and is not done by this file.

## Map contents

The first version was too bare and washed out. This revision is a brighter, more detailed floating-island hub: a stone-and-glass beacon at the central plaza; four distinct, complete structures (a starwatch observatory, timber workshop, glasshouse conservatory, and sail-skiff dock); tiled approach paths, copper lanterns, a denser hand-placed grove, flowers, cliff outcrops, and waterfall ribbons. The four structures are separate, named model groups so they can be edited or replaced individually when the game concept is known.

Every model is built from native Roblox Parts in the `.rbxlx`; there are no external mesh IDs, downloaded Creator Store models, embedded scripts, or plugin dependencies. `generate_map.py` is the source builder for the place file.

The suggested `intelligence.ai` landing page describes an AI creation/chat service, but the page we could inspect did not establish Roblox-ready model export or clear free-use/licensing details. I therefore did not rely on it or upload the place to it. The revised buildings are authored as editable Roblox part models instead of taking unverified website output.

**Validation:** The XML structure and model/instance counts were checked here. Roblox Studio is not installed in this workspace, so the revised place still needs an in-Studio visual/playtest check. The lighting was adjusted specifically to reduce the previous washed-out appearance.
