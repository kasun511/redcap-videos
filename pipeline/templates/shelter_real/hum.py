# hum.py: one realistic human through MPFB. make(name, **macros) -> (body, rig)
import bpy, sys, importlib
sys.path.insert(0, "/home/claude/kb/pyr3/addons")
_ok = False
def boot():
    global _ok
    if _ok: return
    import addon_utils
    import os
    d = bpy.utils.user_resource("EXTENSIONS", path="user_default", create=True)
    if not os.path.exists(d + "/mpfb"): os.symlink("/home/claude/kb/pyr3/mpfb2/src/mpfb", d + "/mpfb")
    addon_utils.extensions_refresh() if hasattr(addon_utils, "extensions_refresh") else None
    m = addon_utils.enable("bl_ext.user_default.mpfb", default_set=True); print("mpfb", m); _ok = True
if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); boot()
    from bl_ext.user_default.mpfb.services.humanservice import HumanService
    o = HumanService.create_human(); print(o, len(o.data.vertices), o.dimensions, [k.name for k in o.data.shape_keys.key_blocks][:12] if o.data.shape_keys else None)
    r = HumanService.add_builtin_rig(o, "default"); print(r, len(r.data.bones), [b.name for b in r.data.bones][:200])
    print([m.name for m in o.modifiers], [g.name for g in o.vertex_groups if not g.name in r.data.bones][:80])
