class physicalobjects:
    def __init__(self, object_id, x, y, shape, material):
        self.object_id = object_id
        self.x = x
        self.y = y
        self.shape = shape
        self.material = material

class wall(physicalobjects):
    def __init__(self, object_id, x1, y1, x2, y2, material):
        super().__init__(object_id, x1, y1, "line", material)
        self.x2 = x2
        self.y2 = y2

class human(physicalobjects):
    def __init__(self, object_id, x, y):
        super().__init__(object_id, x, y, "ellipse", "human tissue")

class transmitter(physicalobjects):
    def __init__(self, object_id, x, y, frequency):
        super().__init__(object_id, x, y, "point", "metal")   
        self.frequency = frequency        

class receiver(physicalobjects):
    def __init__(self, object_id, x, y):
        super().__init__(object_id, x, y, "point", "metal")

        