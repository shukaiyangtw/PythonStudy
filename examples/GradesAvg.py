# 輸入一行字串 str，並以逗號分割為字串串列 lst:
str = input("Please input the grades separated by commas: ")
lst = str.split(",")

# 將字串串列 lst 中的每個字串 s 轉換為整數，並附加到串列 grades:
grades = [ ]
for s in lst:
    grades.append(int(s))

if len(grades) > 0:
    # 將 grades 由大到小排序後顯示:
    grades.sort(reverse=True)
    print(grades)

    # 計算平均:
    avg = sum(grades) / len(grades)

    # 計算中位數:
    i = len(grades) // 2
    median = grades[i]

    # 依照中位數的定義，如果數量是偶數，應該拿中間的兩個數取平均:
    if (len(grades) % 2) == 0:
        median = (median + grades[i+1]) / 2

    # 因為 grades 已經排序過，最大值和最小值直接取串列頭尾即可:
    print(f"Top={grades[0]}, last={grades[-1]}, average={avg:.2f}, median={median:.1f}")
else:
    # 沒有輸入
    print("No input!")

