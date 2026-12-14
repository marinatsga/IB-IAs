"""verify_step1_3.py - numerical checks of Steps 1-3 (Tasks 1-4, 9-13).
Evidence, not proof: it tests finitely many cases to a tolerance of 1e-12."""
import math
import random
from quat import Quat, rotate, rodrigues, from_axis_angle, dot, cross

TOL = 1e-12
one, i, j, k = Quat(1), Quat(0, (1, 0, 0)), Quat(0, (0, 1, 0)), Quat(0, (0, 0, 1))
names = {"1": one, "i": i, "j": j, "k": k}

print("1. Multiplication table (row x column), Task 1.7")
def name_of(q):
    for n, b in names.items():
        if q.close_to(b): return n
        if q.close_to(-b): return "-" + n
    return repr(q)
print("      i     j     k")
for rn in "ijk":
    print(f"  {rn} ", "  ".join(f"{name_of(names[rn] * names[cn]):>4}" for cn in "ijk"))
print("  ijk =", name_of(i * j * k))

print("\n2. Non-commutativity, Task 2")

p = Quat(1, (1, 0, 0)) * Quat(1, (0, 1, 0))
q = Quat(1, (0, 1, 0)) * Quat(1, (1, 0, 0))
print("  (1+i)(1+j) =", p)
print("  (1+j)(1+i) =", q)

print("\n3. (P): xy = -(x.y) + x cross y for 10 random pure quaternions, Task 3")
random.seed(1)
worst = 0
for _ in range(10):
    x = tuple(random.uniform(-5, 5) for _ in range(3))
    y = tuple(random.uniform(-5, 5) for _ in range(3))
    lhs = Quat(0, x) * Quat(0, y)
    rhs = Quat(-dot(x, y), cross(x, y))
    worst = max(worst, max(abs(s - t) for s, t in zip(lhs.components(), rhs.components())))
print(f"  largest difference = {worst:.2e}  ->", "PASS" if worst < 1e-10 else "FAIL")

print("\n4. q v q-bar = (R) for 20 random axes, angles and vectors, Task 11")
worst_vec, worst_scalar = 0, 0
for _ in range(20):
    u = tuple(random.uniform(-1, 1) for _ in range(3))
    theta = random.uniform(-2 * math.pi, 2 * math.pi)
    v = tuple(random.uniform(-3, 3) for _ in range(3))
    q = from_axis_angle(u, theta)
    vq, scalar = rotate(q, v)
    vr = rodrigues(u, theta, v)
    worst_vec = max(worst_vec, max(abs(s - t) for s, t in zip(vq, vr)))
    worst_scalar = max(worst_scalar, abs(scalar))
print(f"  largest vector difference = {worst_vec:.2e}")
print(f"  largest scalar part       = {worst_scalar:.2e}  (Task 11.3 says it is 0)")
print("  ->", "PASS" if max(worst_vec, worst_scalar) < TOL else "FAIL")

print("\n5. q and -q give the same rotation, Task 12")
q = from_axis_angle((1, 2, 3), 1.0)
v = (0.3, -1.2, 2.0)
print("  q v q-bar     =", tuple(round(c, 12) for c in rotate(q, v)[0]))
print("  (-q) v (-q)bar=", tuple(round(c, 12) for c in rotate(-q, v)[0]))

print("\n6. Task 13 and its twin")
q = Quat(1 / math.sqrt(2), (0, 0, 1 / math.sqrt(2)))
print("  q = (1+k)/sqrt2, v = i  ->", tuple(round(c, 12) + 0.0 for c in rotate(q, (1, 0, 0))[0]))
q = Quat(1 / math.sqrt(2), (1 / math.sqrt(2), 0, 0))
print("  q = (1+i)/sqrt2, v = j  ->", tuple(round(c, 12) + 0.0 for c in rotate(q, (0, 1, 0))[0]))
print("  without the conjugate, q v q with q = (1+k)/sqrt2, v = i:",
      Quat(1 / math.sqrt(2), (0, 0, 1 / math.sqrt(2))) * i * Quat(1 / math.sqrt(2), (0, 0, 1 / math.sqrt(2))))
