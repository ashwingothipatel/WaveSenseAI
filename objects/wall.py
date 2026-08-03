from .physical_object import Physicalobject
class Wall(Physicalobject):
    def __init__(self, object_id, x1, y1, x2, y2, material):
        super().__init__(object_id, x1, y1, "Line", material)
        self.x2 = x2
        self.y2 = y2
