import bpy, sys, os, runpy
a = sys.argv[sys.argv.index("--") + 1:]; o, nm, f0, f1, clip = a[0], a[1], int(a[2]), int(a[3]), float(a[4])
s = bpy.context.scene; s.camera.data.clip_start = clip
for c in bpy.data.cameras: c.clip_start = clip
p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
for d in p.devices: d.use = d.type == "OPTIX"
s.cycles.device = "GPU"; s.cycles.samples = 48; s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.denoising_use_gpu = True; s.render.use_persistent_data = True; s.render.resolution_percentage = 100; s.render.fps = 60
im = s.render.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; ff = s.render.ffmpeg; ff.format = "MPEG4"; ff.codec = "H264"; ff.constant_rate_factor = "PERC_LOSSLESS"; ff.ffmpeg_preset = "GOOD"; ff.audio_codec = "NONE"; ff.gopsize = 15
for f in range(f0, f1 + 1, 60):
    e = min(f + 59, f1); s.frame_start, s.frame_end = f, e; t = f"tmp_{nm}2_{f:05d}"; s.render.filepath = os.path.join(o, t + ".mp4"); bpy.ops.render.render(animation=True); c = [x for x in os.listdir(o) if x.startswith(t)]; os.replace(os.path.join(o, c[0]), os.path.join(o, f"{nm}2_{f:05d}.mp4"))
open(os.path.join(o, nm + "2.txt"), "w").write("DONE\n")
