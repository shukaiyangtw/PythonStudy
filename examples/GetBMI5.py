def get_bmi(height, weight=42):
    meters = height / 100  # centimeters to meters
    bmi = weight / (meters * meters)
    return bmi

bmi1 = get_bmi(174, 75)
print(f"Shukai's BMI is {bmi1:.2f}")

bmi2 = get_bmi(weight=54, height=158)
print(f"Yitin's BMI is {bmi2:.2f}")

bmi3 = get_bmi(161)
print(f"Cindy's BMI is {bmi3:.2f}")
