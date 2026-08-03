from .physical_object import Physicalobject
class Transmitter(Physicalobject):
    def __init__(self, object_id, x, y, frequency):
        super().__init__(object_id, x, y, "point", "Metal")   
        self.frequency = frequency