from .physical_object import Physicalobject
class Human(Physicalobject):
    def __init__(self, object_id, x, y):
        super().__init__(object_id, x, y, "Ellipse", "Human Tissue")