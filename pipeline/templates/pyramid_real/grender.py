# grender.py: background render on the graphics card. blender -b file.blend -P grender.py -- OUTDIR first last step samples
import bpy, sys, time, os
a = sys.argv[sys.argv.index("--") + 1:]; out, f0, f1, st, spp = a[0], int(a[1]), int(a[2]), int(a[3]), int(a[4]); os.makedirs(out, exist_ok=True)
p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
for d in p.devices: d.use = d.type == "OPTIX"
s = bpy.context.scene; s.cycles.device = "GPU"; s.cycles.samples = spp; s.cycles.denoiser = "OPTIX" if len(a) > 5 and a[5] == "optix" else "OPENIMAGEDENOISE"; s.cycles.denoising_use_gpu = True; s.render.use_persistent_data = True
log = open(os.path.join(out, "log.txt"), "a")
for f in range(f0, f1 + 1, st):
    q = os.path.join(out, f"{f:05d}.png")
    if os.path.exists(q) and os.path.getsize(q) > 1000: continue
    t = time.time(); s.frame_set(f); s.render.filepath = q; bpy.ops.render.render(write_still=True); log.write(f"{f} {time.time()-t:.2f}\n"); log.flush()
log.write("DONE\n"); log.close()
