from HumanModule import Man, Woman

father = Man("Shukai", 174, 75)
mother = Woman("Yitin", 158, 54)
daughter = Woman("Cindy", 161, 42)

print(f"{father.name}'s BMI is {father.get_bmi():.2f}")
print(f"{mother.name}'s BMI is {mother.get_bmi():.2f}")
print(f"{daughter.name}'s BMI is {daughter.get_bmi():.2f}")

print(f"{father.name} is classified: {father.classify()}")
print(f"{mother.name} is classified: {mother.classify()}")
print(f"{daughter.name} is classified: {daughter.classify()}")
