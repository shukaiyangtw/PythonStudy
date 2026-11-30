# Define a function to calculate the BMI
def get_bmi(height, weight):
    meters = height / 100
    bmi = weight / (meters * meters)
    return bmi

# Try to open the file for reading:
try:
    f = open("HeightsWeights.csv", "rt")
except FileNotFoundError:
    print("HeightsWeights.csv does not exists.")
    exit()

# Prepare three lists for storing the names, the heights, and the weights:
names = []
heights = []
weights = []

# Skip the header row:
f.readline()

# Read the data row by row:
while True:
    str = f.readline()
    if str == "":
        break
    str = str.rstrip()

    # Split the data row by commas:
    lst = str.split(",")

    #Store the separated values in the lists with necessary conversions:
    names.append(lst[0])
    heights.append( int(lst[1]) )
    weights.append( int(lst[2]) )

# Close the file:
f.close()

# Prepare the list for calculated BMI values:
BMIs = []

# For each (height, weight), compute the BMI:
for i in range( len(heights) ):
    BMIs.append( get_bmi(heights[i], weights[i]) )

# Try to open the file for writing:
try:
    f = open("BMIs.csv", "wt")
except Exception as e:
    print(repr(e))
    exit()

# Write the header row of the outputted file:
f.write("Name,BMI\n")

# Write the names and BMI values row by row:
for i in range( len(BMIs) ):
    str = f"{names[i]},{BMIs[i]:.2f}\n"
    f.write(str)

# Close the file:
f.close()


