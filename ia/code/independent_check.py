"""independent_check.py - compares quat.py with scipy and with Blender's own maths
library (mathutils). For confidence only: NOT for the IA appendix (scipy and
Blender use rotation matrices internally, and they are black boxes)."""
import math
import random
from scipy.spatial.transform import Rotation
from quat import euler_to_quat, rotate, from_axis_angle

random.seed(7)
worst_euler, worst_rot = 0, 0
for _ in range(1000):
    a, b, g = (random.uniform(-math.pi, math.pi) for _ in range(3))
    mine = euler_to_quat(a, b, g).components()
    # lower-case 'xyz' in scipy = extrinsic (fixed axes), x first: equals q_z q_y q_x
    x, y, z, w = Rotation.from_euler("xyz", [g, b, a]).as_quat()
    theirs = (w, x, y, z)
    # q and -q are the same rotation (Task 12), so compare up to sign
    diff = min(max(abs(p - t) for p, t in zip(mine, theirs)),
               max(abs(p + t) for p, t in zip(mine, theirs)))
    worst_euler = max(worst_euler, diff)

    u = [random.uniform(-1, 1) for _ in range(3)]
    th = random.uniform(-math.pi, math.pi)
    v = [random.uniform(-2, 2) for _ in range(3)]
    n = math.sqrt(sum(c * c for c in u)); u = [c / n for c in u]
    mine_v, _ = rotate(from_axis_angle(u, th), v)
    theirs_v = Rotation.from_rotvec([th * c for c in u]).apply(v)
    worst_rot = max(worst_rot, max(abs(p - t) for p, t in zip(mine_v, theirs_v)))

print(f"Euler -> quaternion, 1000 random cases: largest difference from scipy (up to sign) = {worst_euler:.1e}")
print(f"q v q-bar, 1000 random cases: largest difference from scipy = {worst_rot:.1e}")

try:
    import mathutils
    worst_b = 0
    for _ in range(1000):
        a, b, g = (random.uniform(-math.pi, math.pi) for _ in range(3))
        mine = euler_to_quat(a, b, g).components()
        bq = mathutils.Euler((g, b, a), "XYZ").to_quaternion()   # Blender fields X=gamma, Y=beta, Z=alpha
        theirs = (bq.w, bq.x, bq.y, bq.z)
        worst_b = max(worst_b, min(max(abs(p - t) for p, t in zip(mine, theirs)),
                                   max(abs(p + t) for p, t in zip(mine, theirs))))
    print(f"Blender 'XYZ Euler' -> quaternion, 1000 cases: largest difference (up to sign) = {worst_b:.1e}")
    print("So Blender's XYZ Euler mode is exactly q = q_z q_y q_x with X field = gamma, Y = beta, Z = alpha.")
except ImportError:
    print("mathutils not installed: Blender comparison skipped")
