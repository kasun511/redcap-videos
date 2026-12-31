import bpy, sys
a = sys.argv[sys.argv.index("--") + 1:]; p = bpy.context.preferences.addons["cycles"].preferences; p.compute_device_type = "OPTIX"; p.get_devices()
for d in p.devices: d.use = d.type == "OPTIX"
s = bpy.context.scene; s.cycles.device = "GPU"; s.cycles.samples = 48; s.cycles.use_denoising = True; s.cycles.denoiser = "OPENIMAGEDENOISE"; s.cycles.denoising_use_gpu = True; s.render.use_persistent_data = True; s.render.resolution_percentage = int(a[1])
im = s.render.image_settings
if hasattr(im, "media_type"): im.media_type = "IMAGE"
im.file_format = "JPEG"; im.quality = 92
for f in a[0].split(","): s.frame_set(int(f)); s.render.filepath = f"{a[2]}_{int(f):05d}.jpg"; bpy.ops.render.render(write_still=True)
