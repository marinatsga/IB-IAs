"""blender_demo.py - builds the Task 15 scene (and the Task 2.6 book test) and renders
every screenshot from the same fixed camera.

Run inside Blender:   blender --background --python blender_demo.py -- OUTDIR
or with the bpy module: python3 blender_demo.py OUTDIR
Blender field mapping: X field = gamma, Y field = beta, Z field = alpha (Task 15.2)."""
import math
import os
import sys

import bpy
from mathutils import Quaternion, Euler

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from quat import euler_to_quat  # noqa: E402

args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else sys.argv[1:]
OUT = os.path.abspath(args[0] if args else "renders")
os.makedirs(OUT, exist_ok=True)
D = math.radians


def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    sc = bpy.context.scene
    # Cycles on the CPU, so it also renders on a machine without a GPU
    sc.render.engine = "CYCLES"
    sc.cycles.device = "CPU"
    sc.cycles.samples = 24
    sc.cycles.use_denoising = False
    sc.render.resolution_x, sc.render.resolution_y = 900, 700
    sc.view_settings.view_transform = "Standard"
    sc.render.film_transparent = True   # white page shows through
    world = bpy.data.worlds.new("w"); sc.world = world
    world.use_nodes = True
    world.node_tree.nodes["Background"].inputs[0].default_value = (1, 1, 1, 1)
    world.node_tree.nodes["Background"].inputs[1].default_value = 0.45
    sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN"))
    sun.data.energy = 2.2
    sun.rotation_euler = (D(35), D(10), D(20))
    sc.collection.objects.link(sun)
    cam_data = bpy.data.cameras.new("cam")
    cam = bpy.data.objects.new("cam", cam_data)
    sc.collection.objects.link(cam)
    cam.location = (7.0, -10.0, 6.0)
    target = bpy.data.objects.new("target", None)
    sc.collection.objects.link(target)
    target.location = (0.3, 0.3, 0.2)
    con = cam.constraints.new("TRACK_TO")
    con.target = target
    con.track_axis, con.up_axis = "TRACK_NEGATIVE_Z", "UP_Y"
    cam_data.lens = 42
    sc.camera = cam
    return sc


def material(name, rgb):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*rgb, 1.0)
    m.use_nodes = True
    bsdf = m.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*rgb, 1.0)
    bsdf.inputs["Roughness"].default_value = 0.6
    return m


def axes():
    """Fixed world axes: red x, green y, blue z (they never move)."""
    cols = {"x": (0.85, 0.1, 0.1), "y": (0.1, 0.6, 0.1), "z": (0.1, 0.25, 0.9)}
    rots = {"x": (0, D(90), 0), "y": (D(-90), 0, 0), "z": (0, 0, 0)}
    for ax in "xyz":
        m = material("ax" + ax, cols[ax])
        bpy.ops.mesh.primitive_cylinder_add(radius=0.03, depth=3.2, rotation=rots[ax])
        c = bpy.context.object
        vec = {"x": (1.6, 0, 0), "y": (0, 1.6, 0), "z": (0, 0, 1.6)}[ax]
        c.location = vec
        c.data.materials.append(m)
        bpy.ops.mesh.primitive_cone_add(radius1=0.1, depth=0.3, rotation=rots[ax])
        t = bpy.context.object
        t.location = tuple(2 * a * 1.0 + (0.15 if a else 0) for a in vec)
        t.data.materials.append(m)
        bpy.ops.object.text_add(location=tuple(2 * a + (0.55 if a else 0) for a in vec))
        txt = bpy.context.object
        txt.data.body = ax
        txt.data.size = 0.45
        txt.data.extrude = 0.02
        txt.data.materials.append(m)
        cam = bpy.context.scene.camera
        tc = txt.constraints.new("TRACK_TO"); tc.target = cam
        tc.track_axis, tc.up_axis = "TRACK_Z", "UP_Y"


def monkey():
    bpy.ops.mesh.primitive_monkey_add(size=2.0)
    m = bpy.context.object
    bpy.ops.object.shade_smooth()
    m.data.materials.append(material("monkey", (0.8, 0.45, 0.15)))
    return m


def render(name):
    path = os.path.join(OUT, name + ".png")
    bpy.context.scene.render.filepath = path
    bpy.ops.render.render(write_still=True)
    return path


def monkey_shot(name, X, Y, Z):
    reset(); axes(); m = monkey()
    m.rotation_mode = "XYZ"
    m.rotation_euler = (D(X), D(Y), D(Z))
    render(name)
    q = m.rotation_euler.to_quaternion()
    return (q.w, q.x, q.y, q.z)


def gimbal_rings(name, X, Y, Z):
    """Draws the three gimbal rings of Blender's XYZ Euler mode.
    Z ring: axis world z. Y ring: axis q_z j q_z-bar. X ring: axis q_z q_y i (q_z q_y)-bar."""
    reset(); axes(); m = monkey(); m.scale = (0.55, 0.55, 0.55)
    m.rotation_mode = "XYZ"; m.rotation_euler = (D(X), D(Y), D(Z))
    qz = Quaternion((0, 0, 1), D(Z)); qy = Quaternion((0, 1, 0), D(Y))
    to_x = Quaternion((0, 1, 0), D(90))   # torus axis z -> x
    to_y = Quaternion((1, 0, 0), D(-90))  # torus axis z -> y
    for label, radius, rgb, q in [("Z", 2.25, (0.1, 0.25, 0.9), qz),
                                  ("Y", 2.0, (0.1, 0.6, 0.1), qz @ to_y),
                                  ("X", 1.75, (0.85, 0.1, 0.1), qz @ qy @ to_x)]:
        bpy.ops.mesh.primitive_torus_add(major_radius=radius, minor_radius=0.05)
        t = bpy.context.object
        t.rotation_mode = "QUATERNION"; t.rotation_quaternion = q
        t.data.materials.append(material("ring" + label, rgb))
    render(name)


def book(name, order):
    """Task 2.6: book flat, cover up (+z), spine towards the viewer (-y side).
    order 'xy': 90 deg about x first, then 90 deg about y (q = q_y q_x).
    order 'yx': y first, then x (q = q_x q_y). Fixed axes throughout."""
    reset(); axes()
    bpy.ops.mesh.primitive_cube_add(size=1)
    b = bpy.context.object
    b.scale = (1.8, 2.5, 0.45)
    bpy.ops.object.transform_apply(scale=True)
    pages = material("pages", (0.95, 0.93, 0.85)); cover = material("cover", (0.8, 0.1, 0.1))
    spine = material("spine", (0.1, 0.2, 0.8))
    for mat in (pages, cover, spine):
        b.data.materials.append(mat)
    for poly in b.data.polygons:
        n = poly.normal
        poly.material_index = 1 if n.z > 0.9 else (2 if n.y < -0.9 else 0)
    qx = Quaternion((1, 0, 0), D(90)); qy = Quaternion((0, 1, 0), D(90))
    b.rotation_mode = "QUATERNION"
    b.rotation_quaternion = (qy @ qx) if order == "xy" else (qx @ qy) if order == "yx" else Quaternion()
    render(name)
    q = b.rotation_quaternion
    return q


if __name__ == "__main__":
    log = []
    book("book_start", "none")
    book("book_x_then_y", "xy")
    book("book_y_then_x", "yx")
    for name, (X, Y, Z) in {"m_0_90_0": (0, 90, 0), "m_30_90_30": (30, 90, 30),
                            "m_0_90_60": (0, 90, 60), "m_30_90_0": (30, 90, 0),
                            "m_0_0_0": (0, 0, 0)}.items():
        q = monkey_shot(name, X, Y, Z)
        log.append(f"{name}: Blender quaternion (W, X, Y, Z) = ({q[0]:.4f}, {q[1]:.4f}, {q[2]:.4f}, {q[3]:.4f})")
    gimbal_rings("gimbal_0_0_0", 0, 0, 0)
    gimbal_rings("gimbal_0_90_0", 0, 90, 0)
    gimbal_rings("gimbal_20_30_40", 20, 30, 40)
    # Task 15.7: start at the locked pose (0, 90, 0) in quaternion mode, then apply a
    # 90 degree turn about the world x-axis on top: new q = r q (r acts last, so on the left).
    reset(); axes(); m = monkey()
    m.rotation_mode = "QUATERNION"
    q0 = Euler((0, D(90), 0), "XYZ").to_quaternion()
    r = Quaternion((1, 0, 0), D(90))
    m.rotation_quaternion = r @ q0
    render("m_locked_plus_90_about_x")
    q = m.rotation_quaternion
    log.append(f"15.7 r q = ({q.w:.4f}, {q.x:.4f}, {q.y:.4f}, {q.z:.4f})")
    with open(os.path.join(OUT, "blender_log.txt"), "w") as f:
        f.write("\n".join(log) + "\n")
    print("\n".join(log))
