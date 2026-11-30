height = float(input("Input your height (cm): ")) / 100
weight = float(input("Input your weight(kg): "))
bmi = weight / (height * height)
print(f"Your BMI is {bmi:.2f}")

if bmi < 18.5:
    print("You are underweight.")
elif bmi >= 35:
    print("You are extremely obese.")
elif bmi >=30:
    print("You are moderately obese.")
elif bmi >=27:
    print("You are slightly obese.")
elif bmi >=24:
    print("You are overweight.")
else:
    print("Your BMI is normal.")
    