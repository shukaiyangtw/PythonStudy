height = 0  # 給 height 和 weight 一個不合理的初始值
weight = 0

# 身高小於 1 公尺 或體重小於 30 公斤都視為不合理的值，除此之外，也檢查輸入是否為數字
while height < 1:
    str = input("Input your height (cm): ")
    if str.isnumeric( ):
        height = float(str) / 100

while weight < 30:
    str = input("Input your weight(kg): ")
    if str.isnumeric( ):
        weight = float(str)

# 進行 BMI 計算
bmi = weight / (height * height)
print(f"Your BMI is {bmi:.2f}")