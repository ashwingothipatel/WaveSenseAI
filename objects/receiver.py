from .physical_object import Physicalobject
class Receiver(Physicalobject):
    def __init__(self, object_id, x, y):
        super().__init__(object_id, x, y, "point", "Metal")