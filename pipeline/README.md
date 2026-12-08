# Red Cap Survives — build pipeline backup

Restores the animation pipeline if the build container is recycled.
**Last full restore: 8 Dec 2026.** The 2 Dec backup was missing the sound library, the
music bed, the brand overlays and the ASR model path, so all of those are covered now.

## Restore

```bash
git clone https://github.com/kasun511/redcap-videos /home/claude/redcap-videos
mkdir -p /home/claude/sf /home/claude/cruise/ep1v3 /home/claude/cruise/brand /home/claude/kb /home/claude/models

cp redcap-videos/pipeline/flat.py      /home/claude/sf/flat.py
cp redcap-videos/pipeline/asr.py       /home/claude/cruise/asr.py
cp redcap-videos/pipeline/sfx3.py      /home/claude/cruise/ep1v3/sfx3.py
cp redcap-videos/pipeline/wiprops.py   /home/claude/kb/wiprops.py
cp redcap-videos/pipeline/coast.py     /home/claude/kb/coast.py
cp redcap-videos/pipeline/coverkit.py  /home/claude/kb/coverkit.py
cp -r redcap-videos/pipeline/templates/* /home/claude/kb/

pip install --break-system-packages pycairo fonttools soundfile numpy sherpa-onnx librosa

python3 redcap-videos/pipeline/mkbgm.py           # writes cruise/ep1v3/bgm.wav
python3 redcap-videos/pipeline/brand/mkbrand.py   # writes cruise/brand/*.png

# the ASR model (asr.py expects it at /home/claude/models/...)
cd /home/claude/models && curl -sL -o pk.tar.bz2 \
  "https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8.tar.bz2" \
  && tar xf pk.tar.bz2 && rm pk.tar.bz2
```

## What is here

| File | What it is |
|---|---|
| `flat.py` | the flat vector style kit (txt, rr, ell, poly, line, glow, guy helpers) |
| `wiprops.py` | shared knowledge-reel props (SS, lab, starfield, fish, scalebar, …) |
| `asr.py` | word-level ASR used to align the narration to the timeline |
| `sfx3.py` | the DSP library post.py pulls `norm/lp/hp/bp/env/whoosh/rustle/boom/creak` from |
| `mkbgm.py` | regenerates the music bed (kept as code, not a 17 MB wav) |
| `brand/mkbrand.py` | regenerates the RED CAP EXPLAINS badge and the @redcapsurvive watermark |
| `coast.py` | Natural Earth 110 m coastlines, simplified — 46 rings, 1031 points |
| `coverkit.py` | the 8 Dec cover look: patterns, pill badge, angled hook plate |
| `templates/` | one finished reel per format, to copy and adapt |

`templates/` holds:
- `cable`, `gone`, `bugs` — the 8 Dec What If batch, **the best starting point**
- `jump`, `bird`, `gills`, `window`, `fireshadow`, `anc`, `hole`, `antarctica` — older
- `sf_p10` — Solar Flash (Arlo + Mia, props.py/tail.py split)
- `r4b_e10` — Room 4B (Flow images + PIL cards)

## Build order for a new reel

1. Copy a template folder and `sed` its absolute paths to the new folder. **Fix
   `sys.path.insert` on line 2 of post.py** — it points at the template otherwise.
2. Write `nar_lines.json`.
3. Voice it in AI Studio (Arlo). **Downloads do not work in the browser pane** — see
   below for the route that does.
4. Convert to 48 kHz mono `nar_raw.wav` and a 16 kHz copy, run `asr.py` over the 16 kHz
   copy, then fix `REPL` in assemble.py so the script spellings match what the ASR
   heard. Numbers are the usual mismatch.
5. `python3 assemble.py` → `bash mk.sh` → **Gate 1 stills** → render parts in parallel
   → `post.py` → **Gate 2 on the finished file**.

## Getting the voiceover out of AI Studio

The built-in browser pane does not write downloads to disk and the Chrome extension is
often not connected. The route that works:

1. Before pressing Run, hook the audio: override the `buffer` setter on
   `AudioBufferSourceNode.prototype` and push every buffer into `window.__bufs`.
   AI Studio streams the speech as hundreds of small 24 kHz mono buffers.
2. After generation, concatenate them into one AudioBuffer, play it into a
   `MediaStreamDestination`, and record with `MediaRecorder`
   (`audio/webm;codecs=opus`, 48 kbps). Real time, so a 60 s reel takes 60 s.
3. Base64 the blob into `window.__b64`, then return it from `javascript_tool`. The
   result overflows the token limit and **the full string is written to a file in the
   container** — that file is the transfer channel.
4. Decode it and `ffmpeg -i nar.webm -ar 48000 -ac 1 nar_raw.wav`.

## Gotchas

- `rm -rf __pycache__` after editing body.py, or post.py imports the stale scenes.
- **Render the last part past the end of the timeline.** The coverage assert tolerates a
  0.5 s shortfall, so a clipped tail slips through.
- Knowledge-reel captions occupy **y 235–340**. Keep headline cards at y ≥ 430.
- The watermark occupies **y 1730–1790**; chips at y ≤ 1700, anything else at y ≤ 1500.
- `WORD(i, w, n, d)` returns `T0(i) + d` when the word is missing — **`d` is an offset
  from the line start, not an absolute time.** Use scene-relative thresholds for
  anything whose timing matters.
- `SS(c, k)` clamps cairo scale to ≥ 2e-3; `scale(0)` raises "invalid matrix". `guy()`
  takes `face=±1` only — `face=0` is an invalid matrix.
- **`noise=alls=4` on flat gradient art is nearly incompressible** — one build came out
  at 339 MB / 46 Mbps. Use `alls=2` with `-maxrate 11M -bufsize 22M`; reels land at
  12–14 MB.
- Several generator names collide between head.py and wiprops.py (`lab`, `fish`, …).
  wiprops is concatenated second, so it wins. Name new props distinctly.
- Delete `part*.mp4`, `vid.mp4`, `base.mp4`, `full.mp4` after each build — disk fills.
