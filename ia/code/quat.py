"""quat.py - a quaternion class built only on the product rule (G).

(G):  (a, x)(b, y) = (ab - x.y,  a y + b x + x cross y)

No matrices are used anywhere. Vectors are plain 3-tuples.
"""
import math


def dot(a, b):
    """Dot product (notation page, 2.6)."""
    return a[0] * b[0] + a[1] * b[1] + a[2] * b[2]


def cross(a, b):
    """Cross product in component form (notation page, 2.6)."""
    return (a[1] * b[2] - a[2] * b[1],
            a[2] * b[0] - a[0] * b[2],
            a[0] * b[1] - a[1] * b[0])


def add(a, b):
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def scale(k, a):
    return (k * a[0], k * a[1], k * a[2])


class Quat:
    """q = w + x i + y j + z k, stored as scalar part w and vector part v."""

    def __init__(self, w, v=(0.0, 0.0, 0.0)):
        self.w = float(w)
        self.v = tuple(float(c) for c in v)

    # ---- the product rule (G), Task 3.6 ----
    def __mul__(self, other):
        a, x = self.w, self.v
        b, y = other.w, other.v
        scalar = a * b - dot(x, y)
        vector = add(add(scale(a, y), scale(b, x)), cross(x, y))
        return Quat(scalar, vector)

    def __neg__(self):
        return Quat(-self.w, scale(-1, self.v))

    def conj(self):
        """q-bar = w - v (Task 4.1)."""
        return Quat(self.w, scale(-1, self.v))

    def norm(self):
        """|q| = sqrt(q q-bar) = sqrt(w^2 + |v|^2) (Task 4.2, 4.4)."""
        return math.sqrt(self.w ** 2 + dot(self.v, self.v))

    def components(self):
        return (self.w,) + self.v

    def close_to(self, other, tol=1e-12):
        return all(abs(p - q) <= tol for p, q in zip(self.components(), other.components()))

    def __repr__(self):
        w, (x, y, z) = self.w, self.v
        return f"({w:+.4f}) + ({x:+.4f})i + ({y:+.4f})j + ({z:+.4f})k"


def from_axis_angle(u, theta):
    """q = cos(theta/2) + sin(theta/2) u, u a unit vector (Task 4.6)."""
    n = math.sqrt(dot(u, u))
    u = scale(1 / n, u)                       # make sure |u| = 1
    return Quat(math.cos(theta / 2), scale(math.sin(theta / 2), u))


def rotate(q, v):
    """Rotate the vector v by the unit quaternion q: v -> q v q-bar (Task 11).
    The conjugate is used because for a unit quaternion q-bar = q^(-1) (Task 4.5)."""
    assert abs(q.norm() - 1) < 1e-12, "rotate() needs a unit quaternion"
    result = q * Quat(0, v) * q.conj()
    return result.v, result.w                  # the scalar part should be 0 (Task 11.3)


def rodrigues(u, theta, v):
    """(R): v' = v cos(theta) + (u x v) sin(theta) + u (u.v)(1 - cos(theta)), |u| = 1."""
    n = math.sqrt(dot(u, u))
    u = scale(1 / n, u)
    c, s = math.cos(theta), math.sin(theta)
    return add(add(scale(c, v), scale(s, cross(u, v))), scale(dot(u, v) * (1 - c), u))


I, J, K = (1, 0, 0), (0, 1, 0), (0, 0, 1)


def euler_to_quat(alpha, beta, gamma):
    """q = q_z q_y q_x (x first, then y, then z, about fixed axes; Task 5)."""
    qz = from_axis_angle(K, alpha)
    qy = from_axis_angle(J, beta)
    qx = from_axis_angle(I, gamma)
    return qz * qy * qx
