import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from core.geometry import *
p1 = point(6,5)
p2 = point(2,2)
v = subtract(p1,p2)

print(v)
print(dot(v,v))
print(magnitude(v))
print(normalize(v))