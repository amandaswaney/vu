import sys; sys.path.insert(0,'/home/user/vu/art')
import scenes, kit, traceback, bpy
for k in sys.argv[1:] or scenes.S:
    try:
        scenes.reset(*((400,200) if k=='neon' else (400,400)), 10, '#1a1c26', .4); scenes.S[k](); kit.save('d_'+k)
    except Exception: traceback.print_exc(limit=3)
