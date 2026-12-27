# Brickford

3D city builder made of bricks. Static site, no build step: Vercel serves `public/`.

- `public/js/sim.js` city rules, `data.js` balance, `world.js` scene, `physics.js` rigid bodies (Rapier)
- `public/js/nations.js` names, colours and streets of each nation; its models are `public/models/<nation>-<era>-1.json`
- `public/js/keep.js` saves as text and the encrypted recovery copy
- `public/js/views.js` City check, Walk and Photo
- `public/js/life.js` street life and festivals (models: `blender/life.py`)
- `public/js/music.js` background music, one piece per nationality and era
- `public/js/trips.js` trams, coaches and trains (models: `blender/more.py`)
- `public/js/i18n.js` translation while the page runs; all texts are in `public/js/words.js` as `English|Uzbek|Russian`
- `public/js/online.js` shared worlds on Supabase; `config.js` holds its public address and key
- `blender/` brick models and the export script (`pip install bpy`, then `python build.py`; nations: `uz.py`, `us.py`, `uk.py`, built by `mkpacks.sh`)
- Database tables and functions live in the Supabase project `brickford` (migrations `brickford_shared_world`, `brickford_trade_challenge_backup`, `brickford_find_and_follow` and `brickford_open_market_guestbook`)

A world is the code in the invite link (`?w=...`). Whoever has the link can see its cities. Players can also make their city findable by name; it is hidden until they agree.

Run locally: `npx serve public`
