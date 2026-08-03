from core.geometry import *

class WaveEngine:

    def __init__(self, world):
        self.world = world

    def trace(self, ray):

        print("Tracing Ray...")
        print(ray)

        closest_hit = None
        closest_distance = float("inf")
        hit_wall = None

        for wall in self.world.walls:

            wall_segment = WallSegment(
                Point(wall.x, wall.y),
                Point(wall.x2, wall.y2)
            )

            hit = find_intersection(ray, wall_segment)

            if hit is not None:

                distance = magnitude(
                    subtract(hit, ray.origin)
                )

                if distance < closest_distance:

                    closest_distance = distance
                    closest_hit = hit
                    hit_wall = wall_segment

        if closest_hit is None:
            print("No hit")
            return

        print("Hit at:", closest_hit)

        normal = wall_normal(hit_wall)

        reflected = reflect(
            ray.direction,
            normal
        )

        print("Wall Normal :", normal)
        print("Reflected :", reflected)