try:
    f = open("HeightsWeights.csv", "rt")
except FileNotFoundError:
    print("HeightsWeights.csv does not exists.")
    exit()

while True:
    str = f.readline()
    if str == "":
        break
    str = str.rstrip()
    print(str)

# lst = f.readlines()
# print(lst)

f.close()
