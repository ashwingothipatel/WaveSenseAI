import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.geometry import *
p1 = Point(6,5)
p2 = Point(2,2)
v = subtract(p1,p2)

print(v)
print(dot(v,v))
print(magnitude(v))
print(normalize(v))

ray = Ray(
    Point(2,2),
    normalize(Vector(1,0))
)
wall = WallSegment(
    Point(6,0),
    Point(6,5)
)
hit = find_intersection(ray, wall)
print(hit)

wall = WallSegment(
    Point(6,0),
    Point(6,5)
)
normal = wall_normal(wall)
incoming = normalize(
    Vector(1,0)
)
reflected = reflect(
    incoming,
    normal
)
print(normal)
print(reflected)