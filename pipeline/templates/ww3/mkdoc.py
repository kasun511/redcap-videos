import json, os
T = json.load(open("/home/claude/kb/ww3/timeline.json")); L = T["lines"]; CN = {"open": "Opening (0:00)"}
for c in sorted(T["cards"], key=lambda c: c["t"]): CN[c["id"]] = f"{c['title'].title()} ({int(c['t']//60)}:{int(c['t']%60):02d})"
S = json.load(open("/home/claude/kb/ww3/docsizes.json")) if os.path.exists("/home/claude/kb/ww3/docsizes.json") else {}
g = lambda k: S.get(k, "TO FILL")
scr = ""; ch = None
for e in L:
    if e["ch"] != ch: ch = e["ch"]; scr += f"\n**{CN[ch]}**\n\n"
    scr += f"{e['i']+1}. {e['text']}\n"
KIT = open("/home/claude/kb/ww3/kit.md").read()
for k, v in S.items(): KIT = KIT.replace("{{" + k + "}}", str(v))
open("/home/claude/redcap-videos/docs_tmp/ww3-film-2026-12-25.md", "w").write(KIT.replace("{{SCRIPT}}", scr.strip())); print(len(KIT) + len(scr), "characters;", "open fields:", KIT.count("{{") - 1)
