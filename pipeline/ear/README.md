# ear: an independent listener

YAMNet (Google, Apache-2.0) names what it hears out of 521 kinds of sound. It is the check that a sound effect really sounds like the thing in the picture, and that a voice does not sound like a machine.

- `pip install ai-edge-litert`
- `ear.py`: `tags(x, sr)` names a sound. For a voice look at the class "Speech synthesizer": a real person scores about 0.01, the old channel voice in the tunnel film 0.11, the new one 0.05.
- `q.py "Creak" "Door"`: the best recordings in `pipeline/sounds` for a kind of sound.
- `best.py`: finds the best moment inside a long recording.
- `loo.py 9a,6a`: takes the sounds of one scene away one by one, to find the one that spoils it (paths are for the tunnel film).
- `scan.py`: goes through a whole library once.
