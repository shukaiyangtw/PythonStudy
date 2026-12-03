try:
    height = float(input("Input your height (cm): ")) / 100
    weight = float(input("Input your weight(kg): "))
    bmi = weight / (height * height)

# except ValueError:
#     print("Invalid input, must be a number!")

# except ZeroDivisionError:
#    print("The height can not be zero!")

except Exception as e:
    print(repr(e))

else:
    print(f"Your BMI is {bmi:.2f}")

finally:
    print("Program finished.")
