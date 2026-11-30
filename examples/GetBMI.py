height = float(input("Input your height (cm): ")) / 100
weight = float(input("Input your weight(kg): "))
bmi = weight / (height * height)
print(f"Your BMI is {bmi:.2f}")