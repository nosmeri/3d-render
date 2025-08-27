import math


class Vector3:
    def __init__(self, x=0, y=0, z=0):
        self.x = x
        self.y = y
        self.z = z

    def __add__(self, other):
        return Vector3(self.x + other.x, self.y + other.y, self.z + other.z)

    def __radd__(self, other):
        return self + other

    def __sub__(self, other):
        return Vector3(self.x - other.x, self.y - other.y, self.z - other.z)

    def __rsub__(self, other):
        return -(self - other)

    def __mul__(self, const):
        return Vector3(self.x * const, self.y * const, self.z * const)

    def __truediv__(self, const):
        return self * (1 / const)

    def __repr__(self) -> str:
        return ", ".join(map(str, (self.x, self.y, self.z)))

    def size(self):
        return math.sqrt(self.x**2 + self.y**2 + self.z**2)

    def normalize(self):
        return self / self.size()

    def copy(self):
        return Vector3(self.x, self.y, self.z)


if __name__ == "__main__":
    v = Vector3(1, 2, 3)

    print(v.normalize())
