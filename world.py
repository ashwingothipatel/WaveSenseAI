from objects import *
class World:
    def __init__(self):
        self.objects = []
    def add_object(self, obj):
        self.objects.append(obj)
    def show_world(self):
        print("====== WaveSenseAI World ======")

        for obj in self.objects:
            print(
                f"{obj.object_id} | Position ({obj.x}, {obj.y}) | Shape:{obj.shape} | Material:{obj.material}")