from dataclasses import dataclass

EPS = 1e-9

@dataclass
class r:
    x: float
    y: float

    def dot(self, other: "r") -> float:
        return self.x * other.x + self.y * other.y

    def cross(self, other: "r") -> float:
        return self.x * other.y - self.y * other.x

    def __sub__(self, other: "r") -> "r":
        return r(self.x - other.x, self.y - other.y)

    def __add__(self, other: "r") -> "r":
        return r(self.x + other.x, self.y + other.y)

    def __mul__(self, k: float) -> "r":
        return r(self.x * k, self.y * k)

    def __rmul__(self, k: float) -> "r":
        return self.__mul__(k)

    def norm2(self) -> float:
        return self.x * self.x + self.y * self.y


@dataclass
class segment:
    p: r
    q: r

    def vec(self) -> r:
        return self.q - self.p

    def len2(self) -> float:
        v = self.vec()
        return v.norm2()

    def contains(self, k: r) -> bool:
        v = self.vec()
        w = k - self.p

        vv = v.norm2()
        if vv < EPS:
            return (abs(k.x - self.p.x) <= EPS) and (abs(k.y - self.p.y) <= EPS)

        if abs(w.cross(v)) > EPS:
            return False

        t = w.dot(v) / vv
        return EPS < t < 1 - EPS
    

n = int(input())

for i in range(n):
    x1, y1, x2, y2, x3, y3 = map(float, input().split())
    p = r(x1,y1)
    q = r(x2,y2)
    k = r(x3,y3)
    pq = segment(p,q)
    qk = segment(q,k)
    if pq.contains(k):
        print("C")
    elif qk.contains(p):
        print("A")
    else:
        print("B")
