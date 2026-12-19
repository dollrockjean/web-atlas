---
site: Messenger
url: https://messenger.abeto.co
studio: Abeto
award: Awwwards Developer Site of the Year 2025; Site of the Day 10 Nov 2025 (from secondary summaries, unverified against the Awwwards award page)
sources: [https://www.awwwards.com/messenger.html (accessed 2026-12-19), https://www.commarts.com/webpicks/messenger (accessed 2026-12-19)]
tags: [game, entertainment, webgl, three.js, multiplayer, atmospheric, hand-drawn, dev-soty]
---
# Messenger

**One big idea:** A calm-but-slightly-strange free browser game on a tiny round planet where the whole stake is delivering messages.

## Concept and story
- You play a teen courier on a small spherical world. No apocalypse, no combat: the aim was a feeling between strangeness and tranquility.
- Mood reference came from mid-sized Asian towns and the team's own photos from trips to Japan.
- A second goal was technical: stress-test Abeto's multiplayer environment tech in a short free project.
- The story was written last. Complex plot ideas were dropped for simple deliveries, and any hand-holding (arrows, tutorials) was cut.
- Seven areas: neighborhood, plaza, cemetery, beach, mountain temple, forest, factory, each with its own soundscape (chatter, waves, factory hum). Music was composed alongside development.

## Art direction (type, color, imagery, layout)
- Deliberately imperfect, hand-drawn look built from custom outlines with adjustable thickness, colour and transparency.
- The palette comes from a 16x16 colour atlas, so changing the atlas shifts the mood of the entire world at once (time of day, tone).
- The sphere world means you can walk in one direction and loop back, so there are no invisible walls.
- UI is built directly in WebGL so every element can animate freely; text is drawn on the GPU for sharpness at any angle.

## Motion and interaction language
- Over-the-shoulder camera with collision tuned for narrow alleys, plus an automatic camera so players do not manage it.
- Controls were kept minimal: one finger on mobile, mouse only on desktop.
- NPCs wander and speak in bubbles, with 3D positional sound.
- Multiplayer players get randomized clothes and hair; a 3D emoji system replaces text chat (also dodges moderation).
- Rooms are capped at ten players to preserve the calm, even though the engine could host far more.

## Tech stack and build (libraries, how hard parts were done, perf tricks)
- Three.js, three-mesh-bvh, vanilla JavaScript, C++ (WebAssembly for glyph generation), Houdini, Blender, Figma, Photoshop. Shaders, controls, camera, networking and back end are custom.
- World modelled as an unwrapped cube converted to a sphere rather than procedurally deforming assets, for faster level-design iteration.
- Four LOD levels that reduce detail with distance while keeping silhouettes, to limit visible popping.
- Assets are tracked and freed when unused; models and textures are split and compressed for older phones. Safari on iPhone is a specific memory risk because the browser kills pages over its limit.
- Outfit updates for other players are spread over time to avoid frame hitches.

## Process and timeline (team size, weeks, steps)
- Interview says a two-person design/developer team built it, as an internal project with self-imposed deadlines, over several months.
- Order of work: planet radius and orientation tests (camera, text, trees on a curved surface), blob placeholders for forests, hand modelling over several weeks from greybox to final, then optimization and mood passes.
- Reported outcome: millions of social impressions and hundreds of concurrent players months after launch (per the studio, unverified independently).

## Why it won (jury-relevant reasons, tied to Design/Usability/Creativity/Content)
- Design: a single stylistic rule (outlines plus a tiny palette) gives a consistent, memorable world.
- Usability: onboarding without tutorials; auto camera; works on phones.
- Creativity: a full multiplayer game as a website, with an unusual tone instead of a power fantasy.
- Content: seven distinct areas with their own sound make the 15-minute length feel authored.
- Developer angle: custom LOD, GPU text, memory discipline on iOS Safari.

## Steal this
- Drive the whole palette from a tiny colour atlas so mood is one asset swap.
- Cap crowds or choices when density would damage the intended feeling.
- Replace chat with emoji or gestures to avoid moderation and keep tone.
- Build a world on a sphere (or loop) to remove edges and boundary handling.
- Spread expensive per-player updates across frames and keep four LOD tiers that preserve silhouette.
- Write the story last; first make the space pleasant to move through.
