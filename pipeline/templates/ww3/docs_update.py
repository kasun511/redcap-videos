"""docs_update.py TASK_ID TIME : edits the local copies of the two shared docs"""
import sys
D = "/home/claude/redcap-videos/docs_tmp/"; task, tm = sys.argv[1], sys.argv[2]
p = D + "TOPICS-ALREADY-POSTED.md"; s = open(p).read(); a = "| **The Deepest Hole On Earth Fits Under A Dinner Plate**"
if "What If World War 3 Started Tomorrow" not in s:
    s = s.replace(a, "| **What If World War 3 Started Tomorrow** (11-minute film, built 25 Dec, **not posted yet**; treat as used) | starts with a mistake: a bird on a radar; fake AI videos; which forces go where; hackers, drones, hypersonic missiles, submarines; 24 war games over Taiwan; life without internet, cash, fuel and food; Princeton's Plan A; what to do in the first 24 hours; nuclear winter and 5 billion hungry; islands, seaweed, mushrooms, the seed vault; Petrov and 1983 |\n" + a, 1)
    b = "- **From the deepest-hole reel:**"; assert b in s
    s = s.replace(b, "- **From the World War 3 film:** nuclear winter, what to do after a nuclear blast, bunkers, false alarms like Petrov's, the year without a summer, the seed vault, drones and hypersonic missiles, a week without internet, power or fuel. Cutting the film itself into parts is fine, if he asks for it.\n" + b, 1)
    open(p, "w").write(s)
p = D + "POSTING-APPROVALS.md"; s = open(p).read()
if "World War 3" not in s:
    i = s.index("## QUEUE, 25 Dec 2026"); j = s.index("\n", i); s = s[:i] + f"## QUEUE, 25 Dec 2026, {tm}: ONE A DAY, ALL APPROVED" + s[j:]
    a = "Each is built, checked and delivered to him. **Instagram and YouTube only.**"; assert a in s
    s = s.replace(a, "Each is built, checked and delivered to him. **Instagram and YouTube only, except the World War 3 film (29 Dec), which also goes to Facebook.** He named Facebook for that film himself: *\"reel for the insta and fb\"* (25 Dec).", 1)
    k = s.index("| **Mon 28 Dec 2026**"); e = s.index("\n", k)
    s = s[:e] + f"\n| **Tue 29 Dec 2026** | **What If World War 3 Started Tomorrow?** (11-minute film: wide for YouTube, tall for Instagram and Facebook) | `claude/ww3-film-2026-12-25.md` | `{task}` |" + s[e:]
    a = "- **If a slot was missed**"; assert a in s
    s = s.replace(a, "- **The World War 3 film is a normal YouTube video, not a Short.** Look for it under Videos in Studio, not under Shorts. Its file is hosted in parts that must be joined first. The steps are in its kit. It went to him on 25 Dec with three covers; A (THIS BIRD STARTS WW3) is used unless he says B or C.\n" + a, 1)
    a = "- Facebook.\n"; s = s.replace(a, "- Facebook (one exception: the World War 3 film).\n", 1); open(p, "w").write(s)
print("ok")
