class Human:

    legs = 2

    def __init__(self, name, height, weight):
        self.name = name
        self.height = height
        self.weight = weight

    def get_bmi(self):
        meters = self.height / 100  # centimeters to meters
        bmi = self.weight / (meters * meters)
        return bmi

class Man(Human):
    def __init__(self, name, height, weight):
        super().__init__(name, height, weight)

    def classify(self):
        if self.height > 175:
            return "the high standard"
        elif self.height >= 172:
            return "about average"
        elif self.height >= 168:
            return "the low standard"
        else:
            return "bottom standard"

class Woman(Human):
    def __init__(self, name, height, weight):
        super().__init__(name, height, weight)

    def classify(self):
        if self.height > 163:
            return "the high standard"
        elif self.height >= 159:
            return "about average"
        elif self.height >= 156:
            return "the low standard"
        else:
            return "bottom standard"
