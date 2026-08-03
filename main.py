from world import World
from objects import *

world = World()

wall1 = Wall("Wall-001",0,0,10,0,"concrete")

human1 = Human("Human-001",5,4)

tx1 = Transmitter("Tx-001",2,2,5e9)

rx1 = Receiver("rx-001",8,6)

world.add_object(wall1)
world.add_object(human1)
world.add_object(tx1)
world.add_object(rx1)

world.show_world()