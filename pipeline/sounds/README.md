# Real sounds

Every file here is a **recording of a real thing or a real instrument**. Nothing is made by code. All of it is CC0 (free, no credit needed).

- `sources.json`: for every file its short name, who recorded it, the licence, and `sounds_like`: what an independent listener (YAMNet, `pipeline/ear/`) hears in it. **Search there first**: `python3 pipeline/ear/q.py "Creak" "Splash, splatter"`.
- Prefixes: `esc` field recordings (ESC-50, only its CC0 clips), `k` Kenney foley, `rb` rubberduck, `bb` and `mc` Ben Burnes, `og` OpenGameArt, `fs` and `x` Freesound, `i` instruments, `d` drums.
- `pipeline/nat.py` plays them: `R("esc:4-125825-B", 2.2, 4.4, rate=.9)` is one cut of a recording, `Band` is a small band of real recorded instruments. Set `Q` to this folder.
- **The goat is `x:goat_kinoton`**: two bleats, 2.07 to 2.92 s ("me-e-e-eh", use this one) and 0.36 to 1.13 s ("maaah", sounds a little like a person).
- More of the same kind: npm packages `@nice2dev/assets-audio`, `game-sound-effects`, `media-cut-workbench-sounds-sfx`; GitHub `lavenderdotpet/CC0-Public-Domain-Sounds` and `karolpiczak/ESC-50` (only the clips marked CC0).

**Do not use.** They look like recordings but the listener hears a telephone, an alarm or a flute in them, and so did he ("like robo"): Kenney's `impact/metal-*`, `impact/glass-*`, `impact/mining-*`, `foley/stone-drag-*`, `doors/creak-*`, `foley/drip-*`; everything in `sfx-brain-kit` and `earshot`; the folders ambience, building, cooking, vehicles, weapons, magic, metronome and the 808 and 909 drums in `@nice2dev/assets-audio`; in OpenGameArt `hiss-*`, `clang-1..3`, `spring-5`, `whoosh-3`, `sheep-*`. Mud played much slower than recorded sounds like a pig or a lion: use the `splash` files for thick mud instead.
