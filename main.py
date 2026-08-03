from core.world import World
from objects.wall import Wall
from objects.human import Human
from objects.transmitter import Transmitter
from objects.receiver import Receiver
from core.engine import WaveEngine
from core.geometry import *

world = World()

wall1 = Wall("Wall-001",0,0,10,0,"Concrete")

human1 = Human("Human-001",5,4)

tx1 = Transmitter("Tx-001",2,2,5e9)

rx1 = Receiver("rx-001",8,6)

world.add_object(wall1)
world.add_object(human1)
world.add_object(tx1)
world.add_object(rx1)

world.show_world()

ray = tx1.emit_ray(
    Vector(1,0)
    )
engine = WaveEngine(world)
ray = Ray(
    origin=Point(tx1.x, tx1.y),
    direction=normalize(
        Vector(1,0)
    )
)
engine.trace(ray)