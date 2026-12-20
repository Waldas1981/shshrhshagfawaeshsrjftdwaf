# One-at-a-time model prompts for Cloverfall Isles

These prompts are prepared for a browser 3D generator such as Meshy or Tripo. Generate **one prop per job**, not a whole map. The wording aims for a shared, stylized low-poly look and Roblox-sized static props. Start with the beacon; only spend credits on the remaining models if the first export imports cleanly.

## Shared settings

- Choose the free model/version that actually allows export (for Meshy, the help page currently says free downloads are limited to untextured **Meshy 6 Lite**).
- Static game prop, clean low-poly geometry, aim for at most 5,000 triangles, no animation, no background, no ground/baseplate, no text or logos.
- Use a shared palette: moss green, warm sandstone, dark timber, deep teal roofs, brass/gold accents, turquoise glass.
- Place the pivot at the center of the bottom footprint; keep the model upright with +Y up. If the generator allows a bounding box, set the size listed for that model in studs.
- Keep the generated file and generation/licence details. Assign colors/materials in Roblox Studio if the free export has no texture.

## Prompts

### 1. Central Sunward Beacon — 16 × 16 × 34 studs

> Create one upright, stylized low-poly fantasy beacon tower for a Roblox floating-island hub. Overall footprint 16 by 16 studs and height 34 studs. A short warm sandstone foundation supports a narrow round grey-green stone shaft with four tall arched window openings. Add a small projecting circular balcony, a tapered stepped deep-teal roof with thin brass trim, and one amber glass lantern at the very top. Clear silhouette readable from a distant overhead camera; simple clean geometry; use separate, clearly named components for stone tower, balcony, roof, and lantern if supported. Center the pivot at ground level. Static environment prop only. No terrain, platform, characters, scenery, text, logos, or extra objects. Low-poly, under 5,000 triangles.

### 2. North Starwatch Observatory — 24 × 24 × 32 studs

> Create one compact fantasy observatory building as a single Roblox-ready low-poly prop. A cylindrical warm-grey stone tower with a ring balcony, four blue-green arched windows, a broad stepped dark-teal roof with brass eaves, a small glowing-lantern mount, and a tiny brass telescope on the balcony. Footprint 24 by 24 studs, height 32 studs; upright, +Y up, pivot centered at the bottom. The style must match a cozy hand-built floating-island game: readable shapes, mossy stone, teal roof, small brass details. Static only, clean low-poly geometry, under 5,000 triangles. No island, ground, background, sky, people, text, or logos. Separate tower, roof, and telescope components if possible.

### 3. East Mosswood Workshop — 28 × 22 × 22 studs

> Create one small stylized timber-and-stone workshop for a Roblox fantasy hub. Rectangular footprint 28 by 22 studs, height 22 studs. Warm sandstone base; dark timber framing; honey-brown plank walls; one large front door; two cyan glass windows; steep two-sided deep-teal roof with brass eave trim; one short stone chimney. The front door must be on the -X side. Upright with +Y up; pivot centered at the bottom. Cozy, clean low-poly game asset, readable from above, under 5,000 triangles. Static building only; no terrain, yard, props, people, text, logos, or background. Separate roof, walls, door, chimney, and window pieces if supported.

### 4. South Cloverglass Conservatory — 30 × 24 × 18 studs

> Create one small fantasy glasshouse for a Roblox floating-island hub. Footprint 30 by 24 studs and height 18 studs. Warm pale-stone sill, dark moss-green wooden frame, tall softly turquoise translucent glass panels, a simple curved glass roof with five thin green ribs, and a centered double door on the -Z side. Clean symmetrical construction; visible frame should remain readable when the glass is transparent. Upright, +Y up, pivot centered at the bottom. Static building only; low-poly, under 5,000 triangles. Do not include plants, ground, platform, people, text, logos, or background. Separate frame, glass, roof, and door components if supported.

### 5. West Windward Skiff — 18 × 24 × 18 studs

> Create one small stylized wooden sail skiff viewed as a game prop, not a real boat. Length 24 studs along Z, width 18 studs, overall height 18 studs. Dark timber hull with a pointed bow toward -Z, golden gunwale, simple plank deck, one centered mast, two cream canvas sails, and a tiny warm amber bow lantern. Upright, +Y up, pivot at the center of the hull bottom. Cozy low-poly style matching moss-green islands, sandstone and deep-teal details. Static prop; under 5,000 triangles. No water, dock, characters, text, logos, or background. Separate hull, mast, and sails if supported.

## Import and keep a credit record

Roblox Studio's **File → Import** flow documents FBX, glTF, and OBJ mesh support. Review the import preview, scale, orientation, texture, and warnings before placing anything. Keep the `.rbxlx` and original parts backup until the imported replacement has been tested.

For every asset, record its name, generator, plan/model version, date, source prompt, file format, license and required attribution. Do not assume a free generation means unrestricted rights: check the specific site's current terms and include attribution when required. See [MODEL_GENERATION_RESEARCH.md](MODEL_GENERATION_RESEARCH.md).
