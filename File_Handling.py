# ==========================
# File Handling（文件读写）
# ==========================

# 文件路径
file_path = r"C:\Users\user\Desktop\workshop\test.txt"

# --------------------------
# 写入（Write）
# --------------------------

# "w"
# 建立新文件，如果文件已经存在，会覆盖旧内容
with open(file_path, "w") as file:
    file.write("Apple\nBanana\nOrange")

# --------------------------
# 追加（Append）
# --------------------------

# "a"
# 建立新文件，如果文件已经存在，会把内容加到最后面
with open(file_path, "a") as file:
    file.write("\nWatermelon")

# --------------------------
# 追加（Tell）
# --------------------------
# tell() 返回的是文件中的位置（以字节为单位），不一定等于行数
with open(file_path, "r") as file:
    print(file.tell())

    file.readline()

    print(file.tell())

    file.seek(0) #把指针移回文件开头

    print(file.tell())

# --------------------------
# 读取（Read）
# --------------------------

# read() -> 一次读取全部内容（String）
with open(file_path, "r") as file:
    data = file.read()

print(type(data))      # <class 'str'>

# readline() -> 一次只读一行
with open(file_path, "r") as file:
    data = file.readline() #没S 只读第一行 
    data2 = file.readline() #没S 只读第二行
    file.seek(0) #把指针移回文件开头
    data3 = file.readline() #没S 读回第一行 因为seek(0)拉回去了

print(type(data))      # <class 'str'>

# readlines() -> 一次读取全部内容（List）
with open(file_path, "r") as file:
    data2 = file.readlines()

print(type(data2))     # <class 'str'>

# --------------------------
# read()
# --------------------------

# String，所以 for 会一个字一个字读取
for char in data:
    print(char)

# --------------------------
# readlines()
# --------------------------

# List，所以 for 会一行一行读取
for line in data2:
    print(line)

# --------------------------
# ⭐ 推荐写法（Modern Python）
# --------------------------

# 不需要 readlines()
# Python 会自动一行一行读取文件
with open(file_path, "r") as file:
    for line in file:
        print(line.strip())
