from objects import *
class world:
    def __init__(self):
        self.objects = []
    def add_object(self, obj):
        self.objects.append(obj)
    def show_world(self):
        print("====== WaveSenseAI World ======")

        for obj in self.objects:
            print(
                f"{obj.object_id} | position ({obj.x}, {obj.y}) | shape:{obj.shape} | material:{obj.material}")