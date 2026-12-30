# gvideo.py: background render on the graphics card into short video parts. blender -b x.blend -P gvideo.py -- OUTDIR samples percent
import bpy, sys, time, os
a = sys.argv[sys.argv.index("--") + 1:]; out, spp, pc = a[0], int(a[1]), int(a[2]); os.makedirs(out, exist_ok=True); nm = os.path.splitext(os.path.basename(bpy.data.filepath))[0]
p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
for d in p.devices: d.use = d.type == "OPTIX"
s = bpy.context.scene; s.cycles.device = "GPU"; s.cycles.samples = spp; s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.denoising_use_gpu = True; s.render.use_persistent_data = True; s.render.resolution_percentage = pc; s.render.fps = 60
im = s.render.image_settings
if hasattr(im, "media_type"): im.media_type = "VIDEO"
im.file_format = "FFMPEG"; ff = s.render.ffmpeg; ff.format = "MPEG4"; ff.codec = "H264"; ff.constant_rate_factor = "PERC_LOSSLESS"; ff.ffmpeg_preset = "GOOD"; ff.audio_codec = "NONE"; ff.gopsize = 15
F0, F1 = s.frame_start, s.frame_end; L = open(os.path.join(out, nm + ".txt"), "a")
for f in range(F0, F1 + 1, 60):
    e = min(F1, f + 59); q = os.path.join(out, f"{nm}_{f:05d}.mp4")
    if os.path.exists(q): continue
    t = time.time(); s.frame_start, s.frame_end = f, e; s.render.use_file_extension = True; tmp = os.path.join(out, f"tmp_{nm}_{f:05d}.mp4"); s.render.filepath = tmp; bpy.ops.render.render(animation=True)
    c = [x for x in os.listdir(out) if x.startswith(f"tmp_{nm}_{f:05d}")]; os.replace(os.path.join(out, c[0]), q); L.write(f"{f} {e} {time.time()-t:.1f}\n"); L.flush()
L.write("DONE\n"); L.close()
