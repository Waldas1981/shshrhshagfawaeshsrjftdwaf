# Roblox game build plan (free-first, safety-first)

This repository currently has no game specification or Roblox project yet. This is the researched production plan; once the game idea is supplied, we can turn it into a scoped playable prototype and iterate feature by feature.

## What the free toolchain can cover

| Need | First choice | What we use it for |
| --- | --- | --- |
| Roblox world, scripting, UI, testing, publishing | **Roblox Studio** | Parts/terrain, Luau scripts, Animation Editor, effects, sound placement, playtests, device emulation. Roblox describes Studio as free; it runs on Windows and macOS. |
| Custom 3D models, rigs, and animations | **Blender** | Original props/characters, UVs, rigging, animation, and exports for import into Studio. Free/open-source. |
| 2D textures, icons, UI art, particle sprites | **Krita** | Hand-made PNG artwork and textures. Free/open-source. |
| Sound editing | **Audacity** | Record/edit original sound, trim, fade, normalize, and export effects. Free/open-source. |
| Optional source-control workflow | **Git + Rojo** | Keep Luau and project files reviewable and easy to diff. This is optional; the initial build can stay in Studio. Verify current downloads and plugin publisher before installing. |

We should prefer the built-in Studio tools before adding more sites or plugins. Studio's built-in ParticleEmitters, Trails, Beams, highlights, lights, and tweens can make polished effects without an external VFX service. Keep particle counts low and check the result at low and high graphics settings, including mobile.

## How we will build it

1. **Turn the idea into a small design brief.** Define the player fantasy, core repeatable loop, camera, target devices, solo/multiplayer, progression, art direction, and what counts as a finished first release. Keep the first playable version deliberately small.
2. **Prototype the core loop in Studio.** Use simple blockout geometry and temporary UI. Build the smallest playable slice first; do not spend time on elaborate art until movement and the main interaction are fun.
3. **Implement maintainable Luau.** Separate server-authoritative gameplay and persistence from client input, presentation, and UI. Add input checks, cooldowns, validation, and clear error handling. Keep source readable and avoid obfuscated or remotely-loaded code.
4. **Make the look cohesive.** Establish a palette, lighting, scale, silhouettes, and UI style. Build most geometry from Studio parts; create only signature assets in Blender/Krita. Make animations in Studio's Animation Editor or Blender and import them as needed.
5. **Add effects and sound with restraint.** Use native Studio effects and custom-made or clearly licensed sounds. Give players volume controls where appropriate. Keep effects readable and performance-friendly.
6. **Test repeatedly.** Run Studio playtests as features land, inspect Output, test multiple clients if multiplayer, and check touch/mobile controls and low graphics quality. Fix functional issues before polishing.
7. **Final review.** Check ownership/permissions and licenses for every imported asset, performance, accessibility/readability, moderation-sensitive content, and the publishing settings. Only publish when the owner is ready.

## Safety rules for websites, assets, and plugins

- Download desktop software only from its official site or official repository. Do not install a plugin just because a video or AI site recommends it; confirm the publisher, permissions, reviews, and whether it is genuinely free (not only a trial or a limited free tier).
- Roblox's Creator Store is useful for references and assets, but third-party models/plugins may contain scripts. Prefer original assets. If we do use a store model, inspect every script/module before enabling it; reject obfuscated code, unexplained `require(assetId)`/remote loading, and scripts unrelated to the asset. Roblox documents sandboxing and capability controls as additional protections, not a reason to skip inspection.
- Keep Roblox credentials private. Never paste passwords, cookies, unpublished project data, private asset links, or API keys into an unfamiliar website or AI tool. We do not need a paid AI service to follow this plan.
- **VirusTotal is a useful second opinion, not a safety certificate.** Its own documentation says it aggregates independent vendor verdicts; URL and file results can differ, and a clean result is not proof a site or download is safe. Scan the exact domain/download when it is time to evaluate a specific candidate, read the individual detections, and avoid uploading private project files to public scanners. Keep the computer's normal antivirus enabled. No candidate site or downloaded file was scanned as part of this planning step.
- **About intelligence.ai:** it was suggested as an example, not verified or selected here. Free-tier limits and service terms can change. We should evaluate any such service only when we know what task it would perform, using its official terms/privacy information and a current reputation check; it is not required for the free-first workflow.

## Research starting points

### Official Roblox docs and video
- [Roblox Studio overview](https://create.roblox.com/docs/studio) — free Studio and its build/script/test tools.
- [Install Studio](https://create.roblox.com/docs/studio/setup) — supported desktop platforms and setup.
- [Creator Hub building tutorial](https://create.roblox.com/docs/tutorials/curriculums/building) — beginner blockout, parts, testing, and publishing flow.
- [Luau scripting docs](https://create.roblox.com/docs/scripting) — Roblox's scripting language and references.
- [ParticleEmitter docs](https://create.roblox.com/docs/effects/particle-emitters) — implementation and performance guidance for common effects.
- [Creator Store docs](https://create.roblox.com/docs/production/creator-store) and [third-party asset security](https://create.roblox.com/docs/scripting/security/third-party-vulnerabilities) — asset/script review and security guidance.
- [Roblox Studio Tutorials playlist on YouTube](https://www.youtube.com/playlist?list=PLib8lkKsQ4i4Ik77nxD78NfMoeUoS_9w7) — official Studio task/tutorial series. Use current Creator Hub docs as the authority when older videos differ from current Studio.

### Free creation tools and scanning limits
- [Blender](https://www.blender.org/) — free, open-source 3D modeling/animation suite; [Roblox's Blender workflow docs](https://create.roblox.com/docs/art/blender) cover exporting/importing.
- [Krita](https://krita.org/) — free, open-source painting and texture tool.
- [Audacity](https://www.audacityteam.org/) — free, open-source audio editor.
- [VirusTotal documentation: URL scanner differences](https://docs.virustotal.com/docs/urlscanner-differs) and [false positives](https://docs.virustotal.com/docs/false-positive) — why a scan is evidence, not a guarantee.

## What I need from you next

Send the game idea in plain language. Helpful details (if you know them): genre, what players do minute-to-minute, single-player or multiplayer, target age/audience, art style, any must-have mechanics, and whether you have a Windows or Mac computer with Roblox Studio. Unknowns are fine; I can propose sensible defaults and a first playable milestone.
