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

father = Man("Shukai", 174, 75)
mother = Woman("Yitin", 158, 54)
daughter = Woman("Cindy", 161, 42)

print(f"{father.name}'s BMI is {father.get_bmi():.2f}")
print(f"{mother.name}'s BMI is {mother.get_bmi():.2f}")
print(f"{daughter.name}'s BMI is {daughter.get_bmi():.2f}")

print(f"{father.name} is classified: {father.classify()}")
print(f"{mother.name} is classified: {mother.classify()}")
print(f"{daughter.name} is classified: {daughter.classify()}")
