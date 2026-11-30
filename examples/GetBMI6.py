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

father = Human("Shukai", 174, 75)
mother = Human("Yitin", 158, 54)
daughter = Human("Cindy", 161, 42)

print(f"{father.name}'s BMI is {father.get_bmi():.2f}")
print(f"{mother.name}'s BMI is {mother.get_bmi():.2f}")
print(f"{daughter.name}'s BMI is {daughter.get_bmi():.2f}")

print(f"{father.name} has {father.legs} legs")
print(f"{mother.name} has {mother.legs} legs")
print(f"{daughter.name} has {daughter.legs} legs")
