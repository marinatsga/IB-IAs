"""verify_step4.py - symbolic and numerical checks of Step 4 (Tasks 5-7).
Uses sympy's own Quaternion type, so it is independent of quat.py."""
import math
from sympy import symbols, cos, sin, sqrt, simplify, trigsimp, expand_trig, Rational, pi, nsimplify
from sympy.algebras.quaternion import Quaternion as Q
from quat import euler_to_quat

A, G = symbols("A G", real=True)          # A = alpha/2, G = gamma/2
r2 = 1 / sqrt(2)

def show(label, q):
    parts = [simplify(trigsimp(c)) for c in (q.a, q.b, q.c, q.d)]
    print(f"  {label}:")
    for name, p in zip(("1", "i", "j", "k"), parts):
        print(f"     {name}-part: {p}")
    return parts

qz = Q(cos(A), 0, 0, sin(A))
qx = Q(cos(G), sin(G), 0, 0)

print("Task 5: q_z q_y at beta = 90 degrees")
qy = Q(r2, 0, r2, 0)
show("q_z q_y", qz * qy)

print("\nTask 6: q = q_z q_y q_x at beta = +90 degrees")
plus = show("q", qz * qy * qx)
d = symbols("delta")
target = [r2 * cos(A - G), -r2 * sin(A - G), r2 * cos(A - G), r2 * sin(A - G)]
ok = all(simplify(expand_trig(p - t)) == 0 for p, t in zip(plus, target))
print("  equals (1/sqrt2)[cos d - sin d i + cos d j + sin d k], d = A - G ?", ok)
print("  |q|^2 =", simplify(sum(p**2 for p in plus)))

print("\nTask 7F: beta = -90 degrees")
qy_m = Q(r2, 0, -r2, 0)
minus = show("q", qz * qy_m * qx)
target = [r2 * cos(A + G), r2 * sin(A + G), -r2 * cos(A + G), r2 * sin(A + G)]
ok = all(simplify(expand_trig(p - t)) == 0 for p, t in zip(minus, target))
print("  equals (1/sqrt2)[cos s + sin s i - cos s j + sin s k], s = A + G ?", ok)

print("\nTask 7G: general beta, b = beta/2 (no single compound angle unless cos b = +-sin b)")
b = symbols("b", real=True)
gen = qz * Q(cos(b), 0, sin(b), 0) * qx
for name, p in zip(("1", "i", "j", "k"), (gen.a, gen.b, gen.c, gen.d)):
    print(f"     {name}-part: {simplify(p)}")

deg = math.radians
print("\nNumerical checks with quat.py (angles in degrees: alpha, beta, gamma)")
for a, bb, g in [(30, 90, 30), (0, 90, 0), (45, 90, 45), (60, 90, 0), (0, 90, 60),
                 (30, -90, -30), (0, -90, 0), (30, 60, 30), (0, 60, 0)]:
    print(f"  ({a:>3}, {bb:>3}, {g:>3}) ->", euler_to_quat(deg(a), deg(bb), deg(g)))

print("\nLost control near the lock (Task 7C / 15.7):")
print("  a 1 degree turn about the world x-axis, applied on top of (0, 90, 0), equals Euler (90, 89, 90):")
from quat import from_axis_angle
lhs = from_axis_angle((1, 0, 0), deg(1)) * euler_to_quat(0, deg(90), 0)
rhs = euler_to_quat(deg(90), deg(89), deg(90))
print("   r q0         =", lhs)
print("   q(90, 89, 90) =", rhs, " equal:", lhs.close_to(rhs))
print("  so a 1 degree change of orientation needs alpha and gamma to jump by 90 degrees each.")
