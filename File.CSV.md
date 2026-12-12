# Python CSV Module

## 1. 什么是 CSV？

CSV = Comma-Separated Values（逗号分隔值）。

CSV 是一种用来储存表格资料的文件格式。

例如 `students.csv`：

```csv
name,score
Alex,85
Mary,92
Tom,76
```

每一行代表一笔资料，每个逗号代表不同的字段。

---

## 2. Import CSV

Python 有内置的 `csv` 模块，不需要额外安装。

```python
import csv
```

---

# Part 1：Reading CSV（读取 CSV）

## 3. csv.reader()

使用 `csv.reader()` 读取 CSV 文件。

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

输出：

```python
['name', 'score']
['Alex', '85']
['Mary', '92']
['Tom', '76']
```

### 重点

- `csv.reader(file)`：创建 CSV 读取器。
- `for row in reader`：逐行读取资料。
- 每一行都会变成一个 List。
- CSV 读取出来的资料默认是 String。

例如：

```python
['Alex', '85']
```

`85` 仍然是 String，需要使用 `int()` 转换。

---

## 4. next(reader)

`next(reader)` 用来手动读取下一行。

CSV 通常第一行是 Header（标题）。

例如：

```csv
name,score
Alex,85
Mary,92
Tom,76
```

如果不需要 Header，可以使用：

```python
import csv

with open("students.csv", "r") as file:
    reader = csv.reader(file)

    next(reader)

    for row in reader:
        print(row)
```

输出：

```python
['Alex', '85']
['Mary', '92']
['Tom', '76']
```

### 注意

`next(reader)` 应该放在 `for` Loop 之前。

错误示范：

```python
for row in reader:
    next(reader)
    print(row)
```

这样会额外读取下一行，导致部分资料被跳过。

---

# Part 2：CSV 转换成 Dictionary

## 5. CSV + Dictionary

假设 CSV 内容：

```csv
name,score
Alex,85
Mary,92
Tom,76
```

目标 Dictionary：

```python
{
    "Alex": 85,
    "Mary": 92,
    "Tom": 76
}
```

代码：

```python
import csv

def load_students():
    student = {}

    with open("students.csv", "r") as file:
        reader = csv.reader(file)
        next(reader)

        for row in reader:
            name = row[0]
            score = int(row[1])

            student[name] = score

    return student


result = load_students()
print(result)
```

输出：

```python
{
    'Alex': 85,
    'Mary': 92,
    'Tom': 76
}
```

### 重点

```python
name = row[0]
score = int(row[1])
```

因为每一行都是 List：

```python
['Alex', '85']
```

所以：

- `row[0]` = Alex
- `row[1]` = 85（String）

需要使用 `int()` 转换数字。

### Dictionary 添加资料

可以使用：

```python
student.update({name: score})
```

也可以使用更简洁的写法：

```python
student[name] = score
```

两种都可以。

---

# Part 3：Writing CSV（写入 CSV）

## 6. csv.writer()

使用 `csv.writer()` 创建 CSV 写入器。

```python
import csv

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)

    writer.writerow(["name", "score"])
    writer.writerow(["Alex", 85])
    writer.writerow(["Mary", 92])
```

生成的 CSV：

```csv
name,score
Alex,85
Mary,92
```

### 重点

`csv.writer(file)`：创建 CSV 写入器。

`writer.writerow()`：写入一行资料。

例如：

```python
writer.writerow(["Alex", 85])
```

会写入：

```csv
Alex,85
```

---

## 7. writerow() vs writerows()

### writerow()

一次写入一行。

```python
writer.writerow(["Alex", 85])
writer.writerow(["Mary", 92])
```

### writerows()

一次写入多行。

```python
students = [
    ["name", "score"],
    ["Alex", 85],
    ["Mary", 92],
    ["Tom", 76]
]

writer.writerows(students)
```

输出：

```csv
name,score
Alex,85
Mary,92
Tom,76
```

### 两者区别

| 方法 | 用途 |
|---|---|
| `writerow()` | 写入一行 |
| `writerows()` | 写入多行 |

`writerows()` 接收一个包含多行资料的 Iterable，通常使用 List。

---

# Part 4：CSV File Modes

## 8. "r"、"w"、"a"

打开 CSV 文件时，可以选择不同模式。

| Mode | 用途 | 说明 |
|---|---|---|
| `"r"` | Read | 读取文件 |
| `"w"` | Write | 写入并覆盖原本内容 |
| `"a"` | Append | 在文件末尾追加内容 |

### Write 模式

```python
with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Alex", 85])
```

注意：`"w"` 会覆盖原本的资料。

### Append 模式

```python
with open("students.csv", "a", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Tom", 76])
```

注意：`"a"` 不会删除原本的资料，而是在末尾追加。

---

## 9. newline=""

写入 CSV 时，建议使用：

```python
with open("students.csv", "w", newline="") as file:
```

`newline=""` 可以避免部分系统在 CSV 写入时出现额外空白行。

这是 Python CSV 文件读写时常见的写法。

---

# Part 5：Dictionary + CSV

## 10. Dictionary 的 items()

假设有一个 Dictionary：

```python
students = {
    "Alex": 85,
    "Mary": 92,
    "Tom": 76
}
```

使用 `.items()`：

```python
for name, score in students.items():
    print(name, score)
```

输出：

```text
Alex 85
Mary 92
Tom 76
```

`.items()` 可以同时取得 Dictionary 的 Key 和 Value。

这在之后把 Dictionary 保存成 CSV 时非常有用。

---

# Part 6：常见错误

## 11. 忘记转换数据类型

错误：

```python
score = row[1]
```

这样取得的是 String。

如果需要进行数学计算：

```python
score = int(row[1])
```

## 12. next(reader) 放错位置

错误：

```python
for row in reader:
    next(reader)
```

正确：

```python
next(reader)

for row in reader:
    print(row)
```

## 13. 忘记 newline=""

建议写入 CSV 时使用：

```python
with open("students.csv", "w", newline="") as file:
```

## 14. 混淆 writerow() 和 writerows()

```python
writer.writerow(["Alex", 85])
```

一次写入一行。

```python
writer.writerows(students)
```

一次写入多行。

---

# Part 7：Quick Reference

| Function / Method | 用途 |
|---|---|
| `import csv` | 导入 CSV 模块 |
| `csv.reader(file)` | 创建 CSV 读取器 |
| `csv.writer(file)` | 创建 CSV 写入器 |
| `next(reader)` | 手动读取下一行 |
| `writer.writerow()` | 写入一行 |
| `writer.writerows()` | 写入多行 |
| `open("file.csv", "r")` | 读取 CSV |
| `open("file.csv", "w")` | 覆盖并写入 CSV |
| `open("file.csv", "a")` | 追加 CSV 资料 |
| `newline=""` | 避免部分系统产生额外空白行 |
| `.items()` | 同时取得 Dictionary 的 Key 和 Value |

---

# Summary

本章节学习了：

1. CSV 文件的基本概念。
2. `import csv`。
3. `csv.reader()`。
4. `next(reader)`。
5. CSV 转换成 Dictionary。
6. `csv.writer()`。
7. `writerow()` 和 `writerows()`。
8. `"r"`、`"w"`、`"a"`。
9. `newline=""`。
10. Dictionary 的 `.items()`。

**核心概念：**

- `csv.reader()` = 读取 CSV。
- `csv.writer()` = 写入 CSV。
- `writerow()` = 写入一行。
- `writerows()` = 写入多行。
- `next(reader)` = 手动读取下一行。
- `Dictionary.items()` = 同时取得 Key 和 Value。
