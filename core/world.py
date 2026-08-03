from objects.wall import Wall
from objects.human import Human
from objects.transmitter import Transmitter
from objects.receiver import Receiver

class World:

    def __init__(self):

        self.objects = []

        self.walls = []

        self.humans = []

        self.transmitters = []

        self.receivers = []

    def add_object(self, obj):

        self.objects.append(obj)

        if isinstance(obj, Wall):
            self.walls.append(obj)

        elif isinstance(obj, Human):
            self.humans.append(obj)

        elif isinstance(obj, Transmitter):
            self.transmitters.append(obj)

        elif isinstance(obj, Receiver):
            self.receivers.append(obj)

    def show_world(self):

        print("====== WaveSenseAI World ======")

        for obj in self.objects:

            print(
                f"{obj.object_id} | Position ({obj.x}, {obj.y}) | "
                f"Shape:{obj.shape} | Material:{obj.material}"
            )