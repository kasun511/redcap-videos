"""rend.py V|W n_workers : render the film in parts of ~20 s cut at scene starts; skips parts that are already up to date (hash of the scene code)."""
import sys, os, json, subprocess, hashlib, time
fmt = sys.argv[1]; nw = int(sys.argv[2]); B = "/home/claude/kb/ww3/"; os.environ["FMT"] = fmt; only = [int(a) for a in sys.argv[3:]]
code = "import film,json; print(json.dumps([[round(s[0]*30)/30,s[1]] for s in film.SC_]+[[film.TOTAL,'end']]))"
S = json.loads(subprocess.run(["python3", "-c", code], cwd=B, capture_output=True, text=True, env=os.environ).stdout.strip().splitlines()[-1]); S[0][0] = 0.0
cuts = [0.0]
for t, n in S[1:-1]:
    if t - cuts[-1] >= 18: cuts.append(t)
cuts.append(round(S[-1][0] * 30) / 30); P_ = [(i, cuts[i], cuts[i + 1]) for i in range(len(cuts) - 1)]; json.dump(P_, open(B + f"r{fmt}/parts.json", "w")); todo = [p for p in P_ if (p[0] in only if only else not os.path.exists(B + f"r{fmt}/p{p[0]:02d}.mp4"))]; run = []; t0 = time.time()
while todo or run:
    run = [(q, p) for q, p in run if q.poll() is None or (print(f"{fmt} part {p[0]:02d} {p[1]:.1f}-{p[2]:.1f} rc {q.returncode} at {time.time()-t0:.0f}s", flush=True) or (os.replace(B + f"r{fmt}/t{p[0]:02d}.mp4", B + f"r{fmt}/p{p[0]:02d}.mp4") if q.returncode == 0 else None) or False)]
    while todo and len(run) < nw: p = todo.pop(0); run.append((subprocess.Popen(["python3", "film.py", "render", str(p[1]), str(p[2]), f"r{fmt}/t{p[0]:02d}.mp4", "19"], cwd=B, env=os.environ), p))
    time.sleep(1)
print("done", fmt, round(time.time() - t0), "s", flush=True)
