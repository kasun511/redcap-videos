# sH.py: the opening. Alien, Red Cap and a worker in front of the pyramid; the two at the sides point at themselves.
from chars import *
import sC
SKINS = [(.27, .125, .06), (.16, .072, .035), (.32, .155, .078)]
def stand(m, f, x, y, yaw, hands, lean=.03, head=0., twist=0., grip=None, curl=.35, w=.12):
    fw = Vector((math.cos(yaw), math.sin(yaw), 0)); lf = Vector((-fw.y, fw.x, 0)); b = Vector((x, y, 0)); W = lambda a, l, z: b + fw * a + lf * l + Vector((0, 0, z))
    hz = m.hz; pz = hz["pelvis"][0].z - .012; m.pose(f, b, yaw, (0, 0, pz), lean, [(W(.02, w, m.ank), 0), (W(-.03, -w, m.ank), 0)], [W(*h) for h in hands], head=head, twist=twist, curl=curl, grip=grip)
def build(f0, f1, who="all"):
    reset(); st = stone(); r = random.Random(8); S = [rock(f"b{i}", C - .012, C - .012, H - .006, i, st, cuts=4) for i in range(5)]
    for q in range(60, 8, -1):
        for x, y in sC.slots(q):
            if y < -sC.edge(q) + 1.5 * C and abs(x) < 30: obj("s", S[r.randrange(5)], (x + 7 + (q * 37 % 10) * .13, y + 60, (60 - q) * H - .1), r.choice([0, math.pi]))
    Man.load(SKINS); a = alien(); c_ = redcap(); w = Man(0); f = f0; Y = -math.pi / 2
    stand(a, f, -.50, .05, Y + .22, [(.255, .06, 1.13), (.10, -.36, .86)], head=.02, curl=.5)
    stand(c_, f, 0., -.16, Y, [(.24, .20, 1.10), (.05, -.33, .82)], curl=.6)
    stand(w, f, .52, .05, Y - .22, [(.05, .33, .82), (.16, -.04, 1.18)], curl=.5)
    n = 160; me = bpy.data.meshes.new("gr"); g = np.linspace(-9, 9, n); vs = [(x, y, noise.noise(Vector((x * .5, y * .5, 0))) * .05 * min(1, max(0, (math.hypot(x, y) - 1.2))) + noise.noise(Vector((x * 5, y * 5, 2))) * .008 - .012) for x in g for y in g]; me.from_pydata(vs, [], [(i * n + j, i * n + j + n, i * n + j + n + 1, i * n + j + 1) for i in range(n - 1) for j in range(n - 1)]); me.materials.append(sand("near")); me.shade_smooth(); obj("near", me)
    bk = obj("back", bpy.data.meshes.new("bk")); bk.data.from_pydata([(-45, 60 - sC.edge(60) + .7, -1), (60, 60 - sC.edge(60) + .7, -1), (60, 58, 50 * H), (-45, 58, 50 * H)], [], [(0, 1, 2, 3)]); bk.data.materials.append(plain("dark", (.10, .065, .035), 1.)); desert(-.12); chips(60, (-3, 3), (-2, 4), 0, sz=(.01, .06), mat=st); sun_sky(38, -118, sky=.19); c = cam(46); look(c, (.05, -3.35, 1.42), (.0, 0, 1.16), f)
if __name__ == "__main__":
    build(1, 1); ca = bpy.context.scene.camera; s = render_set(1080, 1920, 64); s.cycles.adaptive_threshold = .03; s.frame_start = s.frame_end = 1; bpy.ops.wm.save_as_mainfile(filepath="/mnt/user-data/outputs/sH.blend", compress=True); s.render.resolution_percentage = 50; s.cycles.samples = 24; s.frame_set(1); s.render.filepath = "/tmp/h.png"; bpy.ops.render.render(write_still=True)
    ca.animation_data_clear(); look(ca, (-.02, -1.75, 1.60), (-.02, 0, 1.55)); s.render.filepath = "/tmp/h2.png"; bpy.ops.render.render(write_still=True); look(ca, (-.62, -1.35, 1.62), (-.62, 0, 1.56)); s.render.filepath = "/tmp/h3.png"; bpy.ops.render.render(write_still=True)
