"""slerp_vs_euler.py - Section 12 (optional extension).
Interpolate from (alpha, beta, gamma) = (0, 0, 0) to (0, 90, 90) degrees two ways:
  Euler path:  q_E(t) = q_z(0) q_y(90t) q_x(90t)     (angles changed linearly)
  slerp path:  q_S(t) = q1^t = cos(t Phi/2) + sin(t Phi/2) u   (q0 = 1)
and print the rotation axis of q(t) (the unit vector part) at several t."""
import math
from quat import Quat, euler_to_quat, from_axis_angle, rotate

D = math.radians
q1 = euler_to_quat(0, D(90), D(90))
w = q1.w
half = math.acos(w)                      # Phi/2
n = math.sqrt(sum(c * c for c in q1.v))
u = tuple(c / n for c in q1.v)
print(f"q1 = {q1}")
print(f"total angle Phi = {math.degrees(2 * half):.4f} deg, axis u = ({u[0]:.4f}, {u[1]:.4f}, {u[2]:.4f})")


def axis_angle(q):
    n = math.sqrt(sum(c * c for c in q.v))
    if n < 1e-15:
        return (float("nan"),) * 3, 0.0
    return tuple(c / n for c in q.v), math.degrees(2 * math.atan2(n, q.w))


print("\n   t   | Euler path axis            angle  | slerp axis                 angle")
rows = []
for t in [0.1, 0.25, 0.5, 0.75, 1.0]:
    qe = euler_to_quat(0, D(90 * t), D(90 * t))
    qs = from_axis_angle(u, 2 * half * t)
    (ae, the), (as_, ths) = axis_angle(qe), axis_angle(qs)
    rows.append((t, ae, the, as_, ths))
    print(f"  {t:4.2f} | ({ae[0]:+.4f}, {ae[1]:+.4f}, {ae[2]:+.4f}) {the:7.2f} | "
          f"({as_[0]:+.4f}, {as_[1]:+.4f}, {as_[2]:+.4f}) {ths:7.2f}")

# angular speed: angle between q(t) and q(t + dt); constant for slerp, not for Euler
print("\nangle turned in each tenth of the motion (deg):")
for name, f in [("Euler", lambda t: euler_to_quat(0, D(90 * t), D(90 * t))),
                ("slerp", lambda t: from_axis_angle(u, 2 * half * t))]:
    steps = []
    for m in range(10):
        a, b = f(m / 10), f((m + 1) / 10)
        rel = b * a.conj()
        steps.append(math.degrees(2 * math.acos(min(1.0, abs(rel.w)))))
    print(f"  {name}: " + ", ".join(f"{s:.2f}" for s in steps) + f"   total path = {sum(steps):.2f}")
