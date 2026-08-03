from dataclasses import dataclass
import math

@dataclass
class Point:
    x: float
    y: float

@dataclass
class Vector:
    x: float
    y: float 

def subtract(p1: Point, p2: Point):
    return Vector(
        p1.x - p2.x,
        p1.y - p2.y
    )

def dot(a: Vector, b:Vector):
    return a.x*b.x + a.y*b.y

def magnitude(v: Vector):
    return math.sqrt(v.x**2 + v.y**2)

def normalize(v: Vector):
    mag = magnitude(v)
    return Vector(
        v.x/mag,
        v.y/mag
    )

@dataclass
class Ray:
    origin: Point
    direction: Vector

@dataclass
class WallSegment:
    start: Point
    end: Point

def cross(a: Vector, b: Vector):
    return a.x * b.y - a.y * b.x

def find_intersection(ray: Ray, wall: WallSegment):
    p = ray.origin
    r = ray.direction
    q = wall.start
    s = subtract(wall.end,wall.start)

    denominator = cross(r, s)
    if denominator == 0:
     return None

    qp = subtract(q, p)
    t = cross(qp, s) / denominator
    u = cross(qp, r) / denominator

    if t >= 0 and 0 <= u <= 1:
     return Point(
        p.x + t * r.x,
        p.y + t * r.y
    )
    return None
def perpendicular(v: Vector):
    return Vector(
        -v.y,
        v.x
    )
def wall_normal(wall : WallSegment):
    wall_vector = subtract(
        wall.end,
        wall.start
    )
    return normalize(
        perpendicular(wall_vector)
    )
def reflect(direction: Vector, normal: Vector):
    projection = dot(direction, normal)
    return normalize(
        Vector(
            direction.x - 2 *
            projection * normal.x,
            direction.y - 2 *
            projection * normal.y
        )
    )