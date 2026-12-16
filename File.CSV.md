# Python CSV Module Notes

## 1. 什么是 CSV？

CSV = Comma-Separated Values（逗号分隔值），用于储存表格资料。

例如 `students.csv`：

```csv
name,score
Alex,85
Mary,92
Tom,76
```

导入模块：

```python
import csv
```

---

## 2. Reading CSV（读取）

### csv.reader()

逐行读取 CSV，每一行返回一个 List。

```python
with open("students.csv", "r", newline="") as file:
    reader = csv.reader(file)

    for row in reader:
        print(row)
```

输出：

```python
['name', 'score']
['Alex', '85']
['Mary', '92']
```

### next(reader)

跳过 Header（第一行标题）。

```python
reader = csv.reader(file)
next(reader)

for row in reader:
    print(row)
```

注意：`next(reader)` 应放在 Loop 之前。

---

## 3. DictReader（读取成 Dictionary）

`csv.DictReader()` 会自动使用 Header 作为 Dictionary 的 Key。

```python
with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        name = row["name"]
        score = int(row["score"])
        print(name, score)
```

不需要使用 `next(reader)`。

| reader | DictReader |
|---|---|
| 返回 List | 返回 Dictionary |
| `row[0]` | `row["name"]` |
| `row[1]` | `row["score"]` |
| 手动跳过 Header | 自动处理 Header |

注意：读取出来的数字默认仍然是 String，需要使用 `int()` 转换。

---

## 4. Writing CSV（写入）

### csv.writer()

```python
students = [
    ["name", "score"],
    ["Alex", 85],
    ["Mary", 92]
]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(students)
```

常用方法：

- `writer.writerow()`：写入一行。
- `writer.writerows()`：写入多行。

### csv.DictWriter()

直接写入 Dictionary。

```python
students = [
    {"name": "Alex", "score": 85},
    {"name": "Mary", "score": 92}
]

with open("students.csv", "w", newline="") as file:
    writer = csv.DictWriter(
        file,
        fieldnames=["name", "score"]
    )

    writer.writeheader()
    writer.writerows(students)
```

重要方法：

- `fieldnames`：指定 Column 名称和顺序。
- `writeheader()`：写入 Header。
- `writerow()`：写入一个 Dictionary。
- `writerows()`：写入多个 Dictionary。

---

## 5. File Modes（文件模式）

| Mode | 用途 |
|---|---|
| `"r"` | 读取文件 |
| `"w"` | 写入，覆盖原本内容 |
| `"a"` | 追加资料 |

### newline=""

写入 CSV 时，建议使用：

```python
with open("students.csv", "w", newline="") as file:
```

`newline=""` 是 Python CSV 模块推荐的文件打开方式。

**为什么需要它？**

Python 的文本文件处理默认会进行换行符转换。如果不设置 `newline=""`，在某些系统（特别是 Windows）写入 CSV 时，可能出现额外的空白行。

使用 `newline=""` 可以让 CSV 模块自行处理换行符，避免这类问题。

注意：

- `newline=""` 不代表没有换行。
- `writerow()` 仍然会正常写入新的一行。
- 读取 CSV 时也建议使用 `newline=""`。

### newline 参数简单理解

| 写法 | 意思 |
|---|---|
| `newline=None` | 默认换行转换 |
| `newline=""` | 不进行额外的换行转换，由 CSV 模块处理 |
| `newline="\n"` | 指定换行符为 LF |

---

## 6. CSV Advanced Parameters

### delimiter

改变分隔符，默认是逗号。

```python
reader = csv.reader(file, delimiter="|")
```

例如：

```text
Alex|85
Mary|92
```

### quotechar

指定引用文字的引号，默认是双引号。

```python
reader = csv.reader(file, quotechar='"')
```

可以正确处理字段中包含的逗号。

例如：

```csv
Alex,"Likes apples, bananas"
```

### skipinitialspace

跳过分隔符后面的空格。

```python
reader = csv.reader(file, skipinitialspace=True)
```

例如：

```csv
Alex, 85
```

读取后：

```python
['Alex', '85']
```

---

## 7. CSV Data Cleaning（资料清理）

使用 `strip()` 清除字符串两端的空格。

```python
name = row[0].strip()
score = int(row[1].strip())
```

注意：

- `skipinitialspace=True`：处理分隔符后面的空格。
- `strip()`：清除字符串两端的空格。

---

## 8. Exception Handling（异常处理）

CSV 文件可能遇到不同错误。

| Exception | 原因 |
|---|---|
| `FileNotFoundError` | 文件不存在 |
| `ValueError` | 无法转换数字 |
| `IndexError` | List Index 不存在 |

多个 Exception 可以使用 Tuple：

```python
try:
    score = int(row[1])

except (ValueError, IndexError):
    pass
```

CSV 综合异常处理：

```python
def load_students():
    students = {}

    try:
        with open("students.csv", "r", newline="") as file:
            reader = csv.reader(file)
            next(reader)

            for row in reader:
                try:
                    name = row[0].strip()
                    score = int(row[1].strip())
                    students[name] = score

                except (ValueError, IndexError):
                    continue

        return students

    except FileNotFoundError:
        print("File Not Found")
        return {}
```

两层 `try / except`：

- 外层：处理文件错误。
- 内层：处理每一行的资料错误。

---

## 9. Quick Reference

| Function / Method | 用途 |
|---|---|
| `csv.reader()` | 读取 CSV → List |
| `csv.DictReader()` | 读取 CSV → Dictionary |
| `csv.writer()` | 写入 List |
| `csv.DictWriter()` | 写入 Dictionary |
| `next(reader)` | 读取并跳过一行 |
| `writerow()` | 写入一行 |
| `writerows()` | 写入多行 |
| `writeheader()` | 写入 Header |
| `fieldnames` | 指定 Column |
| `newline=""` | 让 CSV 模块处理换行符 |
| `delimiter` | 设置分隔符 |
| `quotechar` | 设置引用字符 |
| `skipinitialspace` | 跳过分隔符后的空格 |
| `strip()` | 清除两端空格 |

---

## Summary

本章节学习：

1. CSV 基础与 `import csv`
2. `csv.reader()` 和 `csv.DictReader()`
3. `csv.writer()` 和 `csv.DictWriter()`
4. `writerow()`、`writerows()`、`writeheader()`
5. 文件模式 `"r"`、`"w"`、`"a"`
6. `newline=""` 换行符处理
7. `delimiter`、`quotechar`、`skipinitialspace`
8. CSV 数据清理
9. CSV + Dictionary + Function
10. CSV + try / except

**核心记忆：**

- `reader` = List
- `DictReader` = Dictionary
- `writer` = 写入 List
- `DictWriter` = 写入 Dictionary
- `newline=""` = 让 CSV 模块正确处理换行符

Python CSV Module — Completed.
