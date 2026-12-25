"""World map data: TopoJSON -> rings per country, pickled once. RING[res] = [(name, id, [np.array(lon,lat), ...]), ...]"""
import json, os, pickle, numpy as np
D = "/home/claude/npm/package/"; C = "/home/claude/kb/ww3/geo.pkl"
def _load(res):
    J = json.load(open(D + f"countries-{res}.json")); sx, sy = J["transform"]["scale"]; tx, ty = J["transform"]["translate"]; A = []
    for a in J["arcs"]: q = np.cumsum(np.array(a, float), 0); A.append(np.stack([q[:, 0] * sx + tx, q[:, 1] * sy + ty], 1))
    def ring(ix):
        out = []
        for k in ix: a = A[k] if k >= 0 else A[~k][::-1]; out.append(a if not out else a[1:])
        return np.concatenate(out)
    L = []
    for g in J["objects"]["countries"]["geometries"]:
        if g["type"] is None or "arcs" not in g: continue
        ps = [g["arcs"]] if g["type"] == "Polygon" else g["arcs"]; L.append((g["properties"]["name"], g.get("id"), [ring(r) for p in ps for r in p[:1]]))
    return L
def data():
    if not os.path.exists(C):
        G = {r: _load(r) for r in ("110m", "50m", "10m")}
        for r in G:                                     # the map file gives Crimea to Russia; most of the world, the UN included, counts it as Ukraine
            ru = next(R for n, _, R in G[r] if n == "Russia"); ua = next(R for n, _, R in G[r] if n == "Ukraine"); k = [i for i, q in enumerate(ru) if 32 < q[:, 0].min() and q[:, 0].max() < 37 and 44 < q[:, 1].min() and q[:, 1].max() < 46.5]
            for i in reversed(k): ua.append(ru.pop(i))
        pickle.dump(G, open(C, "wb"))
    return pickle.load(open(C, "rb"))
if __name__ == "__main__":
    G = data()
    for r in G: print(r, len(G[r]), "countries", sum(len(x) for _, _, R in G[r] for x in R), "points")
    print(sorted(n for n, _, _ in G["110m"]))
