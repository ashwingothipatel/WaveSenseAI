from dataclasses import dataclass
import math

@dataclass
class point:
    x: float
    y: float

@dataclass
class vector:
    x: float
    y: float 

def subtract(p1: point, p2: point):
    return vector(
        p1.x - p2.x,
        p1.y - p2.y
    )

def dot(a: vector, b:vector):
    return a.x*b.x + a.y*b.y

def magnitude(v: vector):
    return math.sqrt(v.x**2 + v.y**2)

def normalize(v: vector):
    mag = magnitude(v)
    return vector(
        v.x/mag,
        v.y/mag
    )
