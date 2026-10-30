# Pandas One-Shot Notes

> **Author:** Nitu Kumari  |  **Source:** `Pandas_oneshot_Notes.pdf` (100 pages)
> Language: English + Hinglish (kept exactly as in the original notes)

---

## 📑 Table of Contents

1. [Pandas Introduction](#1-pandas-introduction)
2. [Pandas Series](#2-pandas-series)
   - 2.1 [What is a Series?](#21-what-is-a-series) · 2.2 [Creating a Series](#22-creating-a-series) · 2.3 [Data Types](#23-data-type-of-series) · 2.4 [Accessing Data](#24-accessing-data-from-series)
   - 2.5 [All Important Methods](#25-series--all-important-methods) · 2.6 [Boolean Indexing](#26-boolean-indexing) · 2.7 [Arithmetic Operations](#27-arithmetic-operations-on-series)
3. [DataFrame](#3-dataframe)
   - 3.1 [Creating a DataFrame](#31-creating-a-dataframe) · 3.2 [Data Selection & Indexing](#32-data-selection-and-indexing) · 3.3 [Filtering](#33-filtering-data) · 3.4 [Aggregate Functions](#34-aggregate-functions) · 3.5 [GroupBy](#35-grouping-groupby) · 3.6 [Pivot Table](#36-pivot-table)
4. [Data Cleaning](#4-data-cleaning)
5. [Sorting & Ranking](#5-sorting-and-ranking)
6. [DateTime, Resampling & Windows](#6-datetime-handling-resampling-rolling--expanding)
7. [Combining DataFrames (merge / join / concat)](#7-combining-dataframes)
8. [Reading & Writing Files (CSV / Excel)](#8-reading--writing-files)
9. [Window Functions](#9-window-functions-in-pandas)
10. [Pandas + SQL (MySQL)](#10-pandas--sql-mysql)
11. [Sales Data Analysis Project (Day 1 – Day 6)](#11-sales-data-analysis-project)

> **Notes on this conversion**
> - All text, examples, outputs, questions and code from the PDF are included.
> - Code indentation (lost in the PDF text layer) has been restored, and a few obvious typos in code were fixed (marked with a `# fixed` comment or a note).
> - The sales project dataset repeats identically on every "Day" page in the PDF, so it is shown **once** in section 11 and reused.

---

# 1. Pandas Introduction

- Pandas is a Powerful Python library used for **data analysis**.
- It is built on top of **NumPy** for fast performance.
- It helps in **data manipulation and cleaning**.
- It provides two main data structures:
  - **Series** (1D)
  - **DataFrame** (2D)
- It supports file operations like **CSV, Excel, JSON**, etc.
- It works well with visualization libraries like **Matplotlib & Seaborn**.

---

# 2. Pandas Series

## 2.1 What is a Series?

A **Series** is a **1-dimensional labeled array** in Pandas.

It can store:

- Integers
- Strings
- Floats
- Python objects

**Think of it as:** a single column of data (like in Excel, SQL Table).

## 2.2 Creating a Series

**Using List:**

```python
import pandas as pd

s = pd.Series([10, 20, 30, 40])
print(s)
```

# Pandas Series: Data Types and Indexing

## Data Type of Series
- Type of data stored in the Series:
  - If Series stores all integers → `dtype` is **int64**
  - If Series stores decimal values → `dtype` is **float64**
  - If Series stores text → `dtype` is **object**
  - If Series stores True/False → `dtype` is **bool**
  - If Series has mixed types → `dtype` becomes **object**

## Missing Values Case
- Integer + Missing → Becomes **float64**
- String + Missing → Remains **object**
- Boolean + Missing → Becomes **object**

## How to Check Data Type of Series
```python
print(s.dtype)


**How to check data type of Series:**

```python
print(s.dtype)
```

**How to change datatype of Series:**

```python
s = s.astype(float)
```

## 2.4 Accessing Data from Series

1. Using Position (Integer Indexing)
   - a. `.iloc[]` (Integer Indexing)
   - b. `.loc[]` (Labeled Indexing)

**Example:**

```python
s = pd.Series([10, 20, 30, 40])
print(s.iloc[0])   # 10
print(s.iloc[2])   # 30

s = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
print(s.loc['a'])  # 10
print(s.loc['c'])  # 30
```

**Access Multiple Values:**

```python
print(s.iloc[[0, 2]])       # by position
print(s.loc[['a', 'c']])    # by label
```

> **Note:**
> - `.loc[]` is strictly **label-based**, so using a position (integer index) instead of a label will raise an error.
> - Even if labels are present, we can access data by position using `.iloc[]`, but `.loc[]` only works with labels.

## 2.5 Series – All Important Methods

### ➤ Basic Info Methods

```python
s = pd.Series([10, 20, 20, 30, None], index=['a','b','c','d','e'])
```

| Method | Meaning |
|---|---|
| `s.head(n)` | First n values |
| `s.tail(n)` | Last n values |
| `s.shape` | Size in tuple |
| `s.size` | Total elements |
| `s.ndim` | Dimension (always 1) |
| `s.dtype` | Data type |
| `s.index` | Index labels |
| `s.values` | Data values |
| `s.index.name` | Set the name of index |

### ➤ Mathematical Methods

```python
s = pd.Series([10, 20, 20, 30, 40])
```

| # | Method | Description | Example → Output |
|---|---|---|---|
| 1 | `s.sum()` | Adds all values in the Series | `print(s.sum())` → `120` |
| 2 | `s.mean()` | Calculates average (sum ÷ count) | `print(s.mean())` → `24.0` |
| 3 | `s.median()` | Returns middle value after sorting | `print(s.median())` → `20` |
| 4 | `s.mode()` | Returns value(s) that appear most | `print(s.mode())` → `0  20` (dtype: int64) |
| 5 | `s.min()` | Finds minimum value | `print(s.min())` → `10` |
| 6 | `s.max()` | Finds maximum value | `print(s.max())` → `40` |
| 7 | `s.prod()` | Multiplies all values | `print(s.prod())` → `4800000` |
| 8 | `s.count()` | Counts non-null values (ignores None) | `print(s.count())` → `5` |

### ➤ Practice Code – Basic Info + Math

```python
import pandas as pd

s = pd.Series([10, 20, 20, 30, 40, None], index=['a','b','c','d','e','f'])
print(s)
print(s.head(2))
print(s.tail(2))
print(s.head())
print(s.ndim)
print(s.shape)
print(s.size)
print(s.index)
print(s.values)
s.index.name = "Grade"
print(s)
print(s.sum())
print(s.mean())
```

**Output:**

```text
a    10.0
b    20.0
c    20.0
d    30.0
e    40.0
f     NaN
dtype: float64

a    10.0          <- s.head(2)
b    20.0
dtype: float64

e    40.0          <- s.tail(2)
f     NaN
dtype: float64

a    10.0          <- s.head()
b    20.0
c    20.0
d    30.0
e    40.0
dtype: float64

1                  <- s.ndim
(6,)               <- s.shape
6                  <- s.size
Index(['a', 'b', 'c', 'd', 'e', 'f'], dtype='object')
[10. 20. 20. 30. 40. nan]

Grade              <- after s.index.name = "Grade"
a    10.0
b    20.0
c    20.0
d    30.0
e    40.0
f     NaN
dtype: float64

120.0              <- s.sum()
24.0               <- s.mean()
```

### ➤ Statistical / Analysis Methods

#### 1. `s.describe()`

Returns important statistics of numeric data like:

| Stat | Meaning |
|---|---|
| count | total non-null values |
| mean | average |
| std | standard deviation |
| min | smallest value |
| 25% | first quartile |
| 50% | median |
| 75% | third quartile |
| max | largest value |

**Example:**

```python
import pandas as pd

s = pd.Series([10, 20, 20, 30, 40])
print(s.describe())
```

**Output:**

```text
count     5.000000
mean     24.000000
std      11.401754
min      10.000000
25%      20.000000
50%      20.000000
75%      30.000000
max      40.000000
dtype: float64
```

> **Note:** ek hi command me pura data ka statistical overview de deta hai.

#### 2. `value_counts()`

Used to count how many times each value appears in a Series.

```python
s = pd.Series([10, 20, 20, 30, 30, 30])
print(s.value_counts())
```

**Output:**

```text
30    3
20    2
10    1
dtype: int64
```

#### 3. `s.unique()`

Returns all unique values (duplicate hata deta hai).

```python
s = pd.Series([10, 20, 20, 30, 30, 30])
print(s.unique())   # output [10 20 30]
```

#### 4. `s.nunique()`

Returns number of unique values.

```python
s = pd.Series([10, 20, 20, 30, 30, 30])
print(s.nunique())  # output 3
```

#### 5. `s.sort_values()`

Sorts the data (values) in ascending order.

```python
print(s.sort_values())
```

#### 6. `s.sort_index()`

Sorts based on index (labels).

#### 7. `agg()` (aggregate)

Ek hi time par multiple operations perform karta hai on a Series.

```python
s = pd.Series([10, 20, 30, 40])
print(s.agg(['sum', 'mean', 'max']))
```

### ➤ Practice Code – Statistical Methods

```python
import pandas as pd

s = pd.Series([50, 20, 20, 30, 40, None], index=['a','b','c','d','e','f'])
print(s.describe())
print(s.value_counts())
print(s.unique())
print(s.nunique())
print(s.sort_values())
print(s.sort_index())
print(s.agg(['sum', 'mean', 'max']))
```

**Output:**

```text
count     5.000000
mean     32.000000
std      13.038405
min      20.000000
25%      20.000000
50%      30.000000
75%      40.000000
max      50.000000
dtype: float64

20.0    2
50.0    1
30.0    1
40.0    1
Name: count, dtype: int64

[50. 20. 30. 40. nan]

4

b    20.0           <- s.sort_values()
c    20.0
d    30.0
e    40.0
a    50.0
f     NaN
dtype: float64

a    50.0           <- s.sort_index()
b    20.0
c    20.0
d    30.0
e    40.0
f     NaN
dtype: float64

sum     160.0       <- s.agg([...])
mean     32.0
max      50.0
```

## 2.6 Boolean Indexing

Boolean Indexing Pandas me ek powerful technique hai jisse hum **True/False condition ke basis par data filter** karte hain.

- Jab hum kisi condition (jaise `>`, `<`, `==`) lagate hain, to result me True/False (boolean) values aati hain.
- Fir us True values ke basis par data select hota hai.

**Example:**

```python
s = pd.Series([10, 25, 30, 15, 50])
print(s > 20)
```

**Output:**

```text
0    False
1     True
2     True
3    False
4     True
dtype: bool
```

### Data-Filter Questions

```python
s = pd.Series([10, 25, 30, 45, 60, 75, 90, -5, 100])
```

- **Q1:** Print values greater than 50
- **Q2:** Print values between 20 and 80
- **Q3:** Print all even numbers *(listed in the code comments of the PDF)*
- **Q4:** Print all odd numbers
- **Q5:** Print all negative values
- **Q6:** Filter values present in `[10, 30, 100]`
- **Q7:** Print values not equal to 100
- **Q8:** Print values less than 20 OR greater than 80
- **Q9:** Print values divisible by 5
- **Q10:** From marks, print:
  - a) Pass students (>= 40)
  - b) Fail students (< 40)

### Code

```python
import pandas as pd

"""
s = pd.Series([10, 25, 30, 15, 50])
print(s[[False, True, False, True, True]])
print(s[s > 20])
s[]
"""

s = pd.Series([10, 25, 30, 45, 60, 75, 90, -5, 100])

# Q2: Print values between 20 and 80
print(s[(s >= 20) & (s <= 80)])

# Q3: Print all even numbers
print(s[s % 2 == 0])
```

## 2.7 Arithmetic Operations on Series

### 1. Basic Arithmetic Operations

```python
s = pd.Series([10, 20, 30, 40])
print(s + 5)   # add
print(s - 5)   # subtract
print(s * 2)   # multiply
print(s / 2)   # divide
```

### 2. Series vs Series Operation

```python
s1 = pd.Series([10, 20, 30])
s2 = pd.Series([1, 2, 3])
print(s1 + s2)
print(s1 * s2)
```

> **Note:** Index match karta hai. Jahan match nahi hota → **NaN** aa jata hai.

### 3. Conditional Math Operation

```python
# 10 se bade numbers ko double karo
print(s[s > 10] * 2)
```

### Questions

```python
import pandas as pd
s = pd.Series([10, 20, 30, 40, 50, 60])
```

- **Q1:** Increase all values greater than 30 by 10%
- **Q2:** Decrease values less than 40 by 5
- **Q3:** Multiply values greater than or equal to 50 by 2
- **Q4:** Add 100 to values less than or equal to 20
- **Q5:** Replace values greater than 40 with their square
- **Q6:** Divide values less than 30 by 2
- **Q7:** Add 10% bonus only to values between 30 and 50
- **Q8:** Convert negative values to positive (use condition)
- **Q9:** Multiply values divisible by 20 by 3
- **Q10:** Increase values greater than 25 by 5 and keep others unchanged

### Code

```python
import pandas as pd

"""
s = pd.Series([10, 20, 30, 40])
print(s + 10)
print(s * 10)
print(s + s * 10 // 100)

s1 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
s2 = pd.Series([1, 2, 3],    index=['a', 'b', 'd'])
print(s1 + s2)

s = pd.Series([10, 20, 30, 40])
print(s[s > 10] * 2)
"""

s = pd.Series([10, 20, 30, 40, 50, 60])

# Q2: Decrease values less than 40 by 5
print(s[s < 40] - 5)

# Add 100 to values less than or equal to 20
print(s[s <= 20] + 100)
s3 = s[s <= 20] + 100
print(s3)
```

---

# 3. DataFrame

A **DataFrame** is a **2-D structure (row & column)** in pandas, similar to an Excel sheet or SQL table. We can keep each column as a **different datatype**.

## 3.1 Creating a DataFrame

### 1. Using a Dict

```python
employees = {
    "EMPID":   [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name":    ["Amit", "Neha", "Rahul", "Priya", "Vikas", "Sneha", "Arjun", "Pooja", "Rohit", "Kiran"],
    "DOB":     ["1995-02-10", "1996-07-15", "1994-03-22", "1997-11-05", "1993-08-18",
                "1998-01-30", "1992-12-12", "1996-05-25", "1994-09-09", "1997-04-14"],
    "Address": ["Delhi", "Mumbai", "Patna", "Kolkata", "Lucknow",
                "Chennai", "Bangalore", "Hyderabad", "Pune", "Jaipur"],
    "Dept":    ["IT", "HR", "Finance", "IT", "Marketing",
                "HR", "Finance", "IT", "Sales", "Marketing"],
    "Post":    ["Developer", "Manager", "Accountant", "Tester", "Executive",
                "HR Executive", "Analyst", "Developer", "Sales Officer", "Manager"],
    "Sal":     [50000, 60000, 55000, 48000, 52000,
                58000, 62000, 51000, 47000, 59000]
}
df = pd.DataFrame(employees)   # fixed: original notes wrote pd.DataFrame(emp)
print(df)
```

**Output:**

```text
   EMPID   Name         DOB    Address       Dept           Post    Sal
0    101   Amit  1995-02-10      Delhi         IT      Developer  50000
1    102   Neha  1996-07-15     Mumbai         HR        Manager  60000
2    103  Rahul  1994-03-22      Patna    Finance     Accountant  55000
3    104  Priya  1997-11-05    Kolkata         IT         Tester  48000
4    105  Vikas  1993-08-18    Lucknow  Marketing      Executive  52000
5    106  Sneha  1998-01-30    Chennai         HR   HR Executive  58000
6    107  Arjun  1992-12-12  Bangalore    Finance        Analyst  62000
7    108  Pooja  1996-05-25  Hyderabad         IT      Developer  51000
8    109  Rohit  1994-09-09       Pune      Sales  Sales Officer  47000
9    110  Kiran  1997-04-14     Jaipur  Marketing        Manager  59000
```

### 2. Using a Nested List

```python
# Nested List (each inner list = one employee record)
data = [
    [101, "Amit",  "1995-02-10", "Delhi",   "IT",        "Developer",  50000],
    [102, "Neha",  "1996-07-15", "Mumbai",  "HR",        "Manager",    60000],
    [103, "Rahul", "1994-03-22", "Patna",   "Finance",   "Accountant", 55000],
    [104, "Priya", "1997-11-05", "Kolkata", "IT",        "Tester",     48000],
    [105, "Vikas", "1993-08-18", "Lucknow", "Marketing", "Executive",  52000]
]

# Column names
columns = ["EMPID", "Name", "DOB", "Address", "Dept", "Post", "Sal"]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)
print(df)
```

### 3. Using a NumPy Array

```python
import numpy as np
import pandas as pd

# Create NumPy Array
data = np.array([
    [101, "Amit",  "1995-02-10", "Delhi",   "IT",        "Developer",  50000],
    [102, "Neha",  "1996-07-15", "Mumbai",  "HR",        "Manager",    60000],
    [103, "Rahul", "1994-03-22", "Patna",   "Finance",   "Accountant", 55000],
    [104, "Priya", "1997-11-05", "Kolkata", "IT",        "Tester",     48000],
    [105, "Vikas", "1993-08-18", "Lucknow", "Marketing", "Executive",  52000]
])

# Column Names
columns = ["EMPID", "Name", "DOB", "Address", "Dept", "Post", "Sal"]

# Create DataFrame
df = pd.DataFrame(data, columns=columns)
print(df)
```

### 4. Using an Excel File

> **Note:** To read an Excel file, first install the Excel module on your system: `openpyxl`.
> Install it with `pip install openpyxl` on the command prompt, then use the following code.

**Example 1:**

```python
import pandas as pd

# Read Excel file
df = pd.read_excel("employee.xlsx")
print(df)
```

> **NOTE:** Keep the CSV file, Excel file, SQL file or other types of file in the **same folder** in which the Python file is saved.

**Example 2 – with Sheet Name**

```python
df = pd.read_excel("employee.xlsx", sheet_name="Sheet1")
print(df)
```

**Example 3 – Multiple Sheets Read**

```python
df = pd.read_excel("employee.xlsx", sheet_name=None)
print(df)   # it creates a Dictionary of DataFrames
# {
#   'Sheet1': DataFrame1,
#   'Sheet2': DataFrame2
# }

df["Sheet1"]

for sheet_name, data in df.items():
    print("Sheet Name:", sheet_name)
    print(data)
```

**Example 4 – Specific Columns Read**

```python
df = pd.read_excel("employee.xlsx", usecols=["EMPID", "Name", "Sal"])
print(df)
```

## 3.2 Data Selection and Indexing

### 1. Column Selection

To select a column we have two ways:

1. Using `[]` → square bracket
2. Using `.` → dot operator

> **NOTE:** Dot operator selects a **single** column at a time, but square bracket can select **multiple** columns at a time.

**Important conditions – Dot (`.`) tabhi use kar sakte ho jab:**

- Column name simple ho (no space)
- Column name valid Python identifier ho
- Column name number se start na ho

```python
# 1. Single Column Select
df["Name"]

# 2. Multiple Columns Select
df[["Name", "Sal"]]

# 3. Using Attribute Style
df.Name
```

### 2. Row Selection

**a. By index position** – use `iloc[]`

```python
print(df.iloc[0])
print(df.iloc[2])
```

*Slicing rows:*

```python
print(df.iloc[0:4])
# or
print(df[0:4])    # row 0,1,2,3
print(df[:3])     # row 0,1,2
print(df[3:])     # row 3 to last
```

**b. By Label indexing**

```python
df.index = ["r1", "r2", "r3"]
print(df.loc["r1"])
print(df.loc["r1", "r3"])
```

### 3. Slicing Rows and Columns Together

```python
print(df.iloc[0:3, 1:3])
# or
df.loc[0:2, ["Name", "Sal"]]
# or
df[["Name"]][0:3]     # Pehle column select, phir rows slice
```

**Q1. Select all rows with all columns**

```python
print(df.loc[:, :])
# or
print(df.iloc[:, :])
# or
print(df)
```

**Q2. Select all rows with EmpID and Name**

```python
print(df.loc[:, ["Empid", "Name"]])
# or
print(df[["EMPID", "Name"]])
```

### Code

```python
import pandas as pd

emp_data = {
    "Empid": [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    "Name":  ["Amit", "Ravi", "Sita", "Neha", "Rahul", "Priya", "Ankit", "Pooja", "Vikas", "Kiran"],
    "City":  ["Patna", "Delhi", "Mumbai", "Kolkata", "Chennai", "Bangalore", "Hyderabad", "Pune",
              "Jaipur", "Lucknow"],
    "Dept":  ["HR", "IT", "Finance", "IT", "Sales", "HR", "IT", "Finance", "Sales", "HR"],
    "Post":  ["Manager", "Developer", "Analyst", "Developer", "Executive", "Manager", "Tester",
              "Analyst", "Executive", "Manager"],
    "Sal":   [50000, 60000, 55000, 62000, 45000, 52000, 48000, 53000, 47000, 51000]
}
df = pd.DataFrame(emp_data)

print(df)
print(df["Empid"])
# print(df.Empid)
print(df[["Empid", "Name", "Sal"]])
print(df.iloc[0])
print(df.iloc[0:4])
# df.index = ["r1","r2","r3","r4","r5","r6","r7","r8","r9","r10"]
# print(df)
print(df.iloc[0:4, 0:3])
print(df.loc[0:4, ["Empid", "Name", "Sal"]])
```

---

## 3.3 Filtering Data

### Practice: Select the Following Records

Using the same `emp_data` DataFrame:

```python
df = pd.DataFrame(emp_data)
print(df)
```

1. Show all employees with salary greater than 50,000
2. Display employees from IT department
3. Get employees whose city is Patna
4. Show employees with salary less than 48,000
5. Display employees whose name is "Ravi"
6. Show employees with salary between 45,000 and 55,000
7. Get employees from HR department and salary > 50,000
8. Display employees from IT or Finance department
9. Show employees whose city is Delhi or Mumbai
10. Display employees whose salary is in `[45000, 47000, 60000]`

**Code:**

```python
df = pd.DataFrame(emp_data)
print(df)

x = df["Sal"] > 50000
print(x)
print(df[df["Sal"] > 50000])

df1 = df[df["Sal"] > 50000]
print(df1)

# Display employees from IT department
print(df[df["Dept"] == 'IT'])

# Show employees with salary between 45,000 and 55,000
print(df[df["Sal"].between(45000, 55000)])
print(df[(df["Sal"] >= 45000) & (df["Sal"] <= 55000)])

# Get employees from HR department and salary > 50,000
print(df[(df["Dept"] == 'HR') & (df["Sal"] > 50000)])

# Display employees from IT or Finance department
print(df[df["Dept"].isin(["IT", "Finance"])])
```

### String Filtering in Pandas

- Pandas me string filtering ka use **text (string) data** ko filter karne ke liye hota hai.
- Iske liye **`.str` accessor** use hota hai, jo string operations allow karta hai.

**Common string filtering methods in Pandas (`.str`):**

| Method | Meaning |
|---|---|
| `str.contains("text")` | check karta hai string ke andar text present hai ya nahi |
| `str.startswith("text")` | string kis word/letter se start ho rahi hai |
| `str.endswith("text")` | string kis word/letter pe end ho rahi hai |
| `str.lower()` / `str.upper()` | case convert karne ke liye (filter me useful) |
| `str.len()` | string ki length check karne ke liye *(actual method name: `str.len()`)* |
| `str.replace()` | string me value replace karne ke liye |
| `str.strip()` | extra spaces remove karne ke liye |

**Dict for DataFrame:**

```python
import pandas as pd

data = {
    "Name":  ["Ravi", "Amit", "Sita", "Rahul", "Ankit", "Riya", "Sumit"],
    "City":  ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Kolkata"],
    "Email": ["ravi@gmail.com", "amit@yahoo.com", "sita@gmail.com",
              "rahul@outlook.com", "ankit@gmail.com", "riya@yahoo.com", "sumit@gmail.com"]
}
df = pd.DataFrame(data)
```

**Questions:**

1. Filter records where the Name is exactly "Ravi".
2. Retrieve rows where the City is "Patna".
3. Select all records where the Name contains the substring "a".
4. Extract rows where the Name starts with the letter "R".
5. Identify records where the Name ends with the letter "t".
6. Filter records where the Email domain is "gmail.com".
7. Retrieve rows where the Name contains "i" and City is "Patna".
8. Select records where the Name contains "a" OR City is "Delhi".
9. Extract records where the Email ends with "yahoo.com".
10. Perform a case-insensitive search to find Names containing "ra".
11. Filter records where the Name does NOT contain the substring "a".
12. Retrieve rows where the length of Name is exactly 5 characters.
13. Extract records where the Email username (before '@') contains the letter "r".
14. Filter rows where the City starts with the letter "A".
15. Identify records where the Name contains only vowels (a, e, i, o, u) using regex.

**Code:**

```python
import pandas as pd

data = {
    "Name":  ["Ravi", "Amit", "Sita", "Rahul", "Ankit", "Riya", "Sumit"],
    "City":  ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Kolkata"],
    "Email": ["ravi@gmail.com", "amit@yahoo.com", "sita@gmail.com",
              "rahul@outlook.com", "ankit@gmail.com", "riya@yahoo.com", "sumit@gmail.com"]
}
df = pd.DataFrame(data)
print(df)

print(df[df["Name"].str.startswith("R")])
print(df[df["Name"].str.endswith("l")])
print(df[df["Name"].str.contains("a")])
print(df[df["Email"].str.endswith("gmail.com")])
print(df[df["Name"].str.lower().str.startswith("r")])
```

### Pandas `query()` Function

`query()` ka use DataFrame ko filter karne ke liye **SQL-like syntax** me hota hai.

- Ye boolean indexing ka **clean aur readable alternative** hai.
- Column names directly use hote hain (**quotes ke bina**).
- Complex conditions bhi easily likh sakte ho (`and`, `or`, `not`).
- Variables use karne ke liye `@` symbol use hota hai.

**Basic Syntax:**

```python
df.query("condition")

# Example:
df.query("City == 'Patna'")
```

**Dataset:**

```python
import pandas as pd

data = {
    "Name":       ["Ravi", "Amit", "Sita", "Rahul", "Ankit", "Riya", "Sumit", "Neha", "Karan", "Pooja"],
    "Age":        [25, 30, 28, 35, 27, 24, 32, 29, 31, 26],
    "City":       ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Kolkata", "Mumbai", "Delhi",
                   "Patna"],
    "Department": ["IT", "HR", "Finance", "IT", "HR", "IT", "Finance", "HR", "IT", "Finance"],
    "Salary":     [50000, 60000, 45000, 70000, 40000, 55000, 48000, 52000, 65000, 43000],
    "Email": [
        "ravi@gmail.com", "amit@yahoo.com", "sita@gmail.com",
        "rahul@outlook.com", "ankit@gmail.com", "riya@yahoo.com",
        "sumit@gmail.com", "neha@gmail.com", "karan@yahoo.com", "pooja@gmail.com"
    ]
}
df = pd.DataFrame(data)
print(df)
```

**Questions:**

1. Retrieve records where Salary > 50,000
2. Filter rows where City is "Patna"
3. Select records where Age < 30
4. Retrieve rows where Department is "IT"
5. Filter records where Salary <= 45,000
6. Retrieve records where Salary > 50,000 AND City is "Patna"
7. Select records where City is "Delhi" OR "Mumbai"
8. Filter rows where Age is between 25 and 35
9. Retrieve records where Department is not "HR"
10. Filter rows where Salary is in [40000, 50000, 60000]
11. Retrieve employees who are from Patna and working in IT department
12. Filter employees whose Salary is high (>60,000) but Age < 30
13. Select employees whose Name does NOT contain "i" AND City is not "Delhi"
14. Retrieve employees whose Email domain is gmail AND Department is HR
15. Filter records where Salary is highest in the dataset

**Code:**

```python
df = pd.DataFrame(data)
print(df)

print(df.query("Salary>50000"))
print(df.query("Salary>50000 and City=='Patna'"))

# Select records where Age < 30
print(df.query("Age < 30"))

# Select records where City is "Delhi" OR "Mumbai"
print(df.query("City =='Delhi' or City=='Mumbai'"))

# Retrieve records where Department is not "HR"
print(df.query("Department!='HR'"))
```

### Fancy Indexing

- Fancy Indexing ka matlab hai **multiple rows ya columns ko ek saath select karna** using list, array, ya conditions.
- Ye simple indexing se advanced hota hai aur flexible data selection allow karta hai.
- Isme hum specific indexes ya column names ka list pass karte hain.
- Boolean conditions ke through bhi filtering kar sakte hain (**most common use**).
- Data analysis me iska use subset selection aur filtering ke liye hota hai.

**Data:**

```python
data = {
    "Name":   ["Ravi", "Amit", "Sita", "Rahul", "Ankit"],
    "Salary": [50000, 60000, 45000, 70000, 40000],
    "City":   ["Patna", "Delhi", "Patna", "Mumbai", "Delhi"]
}
df = pd.DataFrame(data)
```

```python
# 1. Multiple Columns Select
df[["Name", "Salary"]]

# 2. Multiple Rows Select (by position)
df.iloc[[0, 2, 4]]

# 3. Rows + Columns Select
df.iloc[[0, 2], [0, 1]]

# 4. Label Based Selection
df.loc[[0, 3], ["Name", "City"]]
```

### Condition-Based Questions (Conditional Updates)

1. Employees ko 10% bonus do jinka Salary 50,000 se zyada ho
2. Jinke Salary 30,000 se kam hai, unki salary me 2,000 add karo
3. IT department ke employees ki salary me 5,000 increase karo
4. Jinka Age 40 se zyada hai, unhe "Senior" category me mark karo
5. Jinki Salary 40,000 se 70,000 ke beech hai, unko 10% bonus do
6. Patna city ke employees ki salary me 8% increment karo
7. Jinki Salary 50,000 ya usse kam hai, unko fixed 3,000 bonus do
8. Jinke Department = HR aur Salary 40,000 se zyada hai, unhe 12% bonus do
9. Jinka Age 25 se kam hai ya Salary 30,000 se kam hai, unhe "Fresher" mark karo
10. Jinki Salary average salary se zyada hai, unhe "High Earner" category me daalo

**Data-set:**

```python
data = {
    "Name":       ["Amit", "Ravi", "Neha", "Priya", "Karan", "Anjali", "Vikas", "Sneha", "Rahul", "Pooja"],
    "Age":        [25, 42, 30, 35, 28, 45, 23, 38, 50, 27],
    "Department": ["IT", "HR", "Finance", "IT", "HR", "Finance", "IT", "HR", "Finance", "IT"],
    "City":       ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Mumbai", "Patna", "Delhi",
                   "Mumbai"],
    "Salary":     [28000, 65000, 48000, 72000, 39000, 55000, 26000, 61000, 80000, 45000],
    "Profit":     [2000, -500, 3000, 7000, -1000, 4000, 1500, 3500, 9000, -200]
}
```

**Code:**

```python
df = pd.DataFrame(data)
print(df)

# Employees ko 10% bonus do jinka Salary 50,000 se zyada ho
df.loc[df["Salary"] > 50000, "Bonus"] = df["Salary"] * 10 / 100
print(df)

# Jinke Salary 30,000 se kam hai, unki salary me 2,000 add karo
df.loc[df["Salary"] < 30000, "Salary"] = df["Salary"] + 2000
print(df)

# 3. IT department ke employees ki salary me 5,000 increase karo
df.loc[df["Department"] == "IT", "Salary"] = df["Salary"] + 5000
print(df)

# Jinka Age 25 se kam hai ya Salary 30,000 se kam hai, unhe "Fresher" mark karo
df.loc[(df["Age"] < 25) | (df["Salary"] < 30000), "Mark"] = "Fresher"
print(df)
```

### Some Important Functions Used in Data Filtering

| Function | Use |
|---|---|
| `.isin()` | Multiple values filter |
| `.between()` | Range filter (`inclusive="neither"` to exclude both ends) |
| `.nlargest()` | Find biggest values from given column → `df.nlargest(n, "column_name")` |
| `.nsmallest()` | Find smallest values from given column → `df.nsmallest(n, "column_name")` |
| `.sample()` | Random number of rows selection → `df.sample(n)` |
| `.head()` | Top 5 rows by default |
| `.tail()` | Bottom 5 rows by default |

**Data-set:**

```python
data = {
    "Name":       ["Amit", "Ravi", "Neha", "Priya", "Karan", "Anjali", "Vikas", "Sneha", "Rahul", "Pooja"],
    "Age":        [25, 42, 30, 35, 28, 45, 23, 38, 50, 27],
    "Department": ["IT", "HR", "Finance", "IT", "HR", "Finance", "IT", "HR", "Finance", "IT"],
    "City":       ["Patna", "Delhi", "Patna", "Mumbai", "Delhi", "Patna", "Mumbai", "Patna", "Delhi",
                   "Mumbai"],
    "Salary":     [28000, 65000, 48000, 72000, 39000, 55000, 26000, 61000, 80000, 45000],
    "Profit":     [2000, -500, 3000, 7000, -1000, 4000, 1500, 3500, 9000, -200]
}
```

**Code:**

```python
import pandas as pd

df = pd.DataFrame(data)
print(df)

print(df[df["City"].isin(["Patna", "Delhi"])])
print(df[df["Age"].isin([25, 45, 50])])
print(df[df["Salary"].between(30000, 50000, inclusive="neither")])
print(df.nlargest(5, "Salary"))
print(df.nsmallest(5, "Salary"))
print(df.head())
print(df.head(2))
print(df.tail(3))
print(df.sample(3))
```

---

## 3.4 Aggregate Functions

Aggregate function (aggregation) ka use hota hai **data ko summarize** karne ke liye — jaise total, average, max, min, etc.

**In short:** multiple values → single result

### Common Aggregate Functions in Pandas

| # | Function | Meaning | Example |
|---|---|---|---|
| 1 | `sum()` | Adds all values together (e.g. total salary) | `df["Salary"].sum()` |
| 2 | `mean()` | Finds the average (total ÷ number of values) | `df["Salary"].mean()` |
| 3 | `max()` | Gives the largest value (e.g. highest salary) | `df["Salary"].max()` |
| 4 | `min()` | Gives the smallest value (e.g. lowest marks) | `df["Salary"].min()` |
| 5 | `count()` | Counts how many values are present (ignores missing values), e.g. number of employees | `df["Salary"].count()` *(the PDF shows `mean()` here by mistake)* |
| 6 | `nunique()` | Counts number of unique (different) values (e.g. number of different cities) | `df["Dept"].nunique()` |

### Multiple Aggregate Functions using `.agg()`

```python
print(df["Salary"].agg(['sum', 'mean', 'max', 'min']))
```

### Apply on Multiple Columns

```python
print(df.agg({
    "Salary": ['sum', 'mean'],
    "Age":    ['max', 'min']
}))
```

**Data:**

```python
data = {
    "Name":   ["A", "B", "C", "D"],
    "Salary": [30000, 50000, 40000, 60000],
    "Age":    [22, 25, 23, 30]
}
```

**Code:**

```python
import pandas as pd
import numpy as np

data = {
    "Name":   ["A", "B", "C", "D", "E"],
    "Salary": [30000, 50000, 40000, 30000, np.nan],
    "Age":    [22, 25, 23, 30, 23]
}
df = pd.DataFrame(data)
print(df)

print(df["Salary"].sum())
print(df["Salary"].max())
print(df["Salary"].mean())
print(df["Salary"].min())
print(df["Salary"].count())
print(df["Salary"].nunique())
print(df["Salary"].agg(['sum', 'max', 'mean']))

print(df.agg({
    "Salary": ['sum', 'mean'],
    "Age":    ['max', 'min']
}))
```

---

## 3.5 Grouping (`groupby`)

Grouping in Pandas ka matlab hota hai data ko **categories (groups)** me divide karke unpe operations perform karna — jaise sum, mean, count, etc.

DataFrame provides `groupby()` for this purpose.

```python
# 1. Group by Single Column
df.groupby("Dept")

# 2. Group + Aggregate Function
df.groupby("Dept")["Salary"].mean()
df.groupby("Dept")["Salary"].sum()
df.groupby("Dept")["Salary"].count()

# 3. Multiple Aggregations
df.groupby("Dept")["Salary"].agg(["sum", "mean", "max", "min"])

# 4. Group by Multiple Columns
df.groupby(["Dept", "Name"])["Salary"].sum()

# 5. Reset Index (Readable Output)
df.groupby("Dept")["Salary"].mean().reset_index()
```

**Data:**

```python
data = {
    "Name":   ["A", "B", "C", "D", "E", "F"],
    "Dept":   ["IT", "HR", "IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000, 42000],
    "Age":    [25, 30, 28, 35, 27, 32]
}
```

**Questions:**

- Q1. Find total salary department-wise
- Q2. Find average salary department-wise
- Q3. Count number of employees in each department
- Q4. Find maximum salary in each department
- Q5. Find minimum age in each department
- Q6. Apply multiple aggregations (sum, mean, max)
- Q7. Group by Dept and Name, then sum salary
- Q9. Find average age in each department
- Q10. Total salary of IT department only
- Q11. Find highest paid employee in each department

*(Q8 is not present in the original PDF.)*

**Code:**

```python
import pandas as pd

data = {
    "Name":   ["A", "B", "C", "D", "E", "F"],
    "Dept":   ["IT", "HR", "IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000, 42000],
    "Age":    [25, 30, 28, 35, 27, 32]
}
df = pd.DataFrame(data)
print(df)

print(df.groupby("Dept")["Salary"].sum().reset_index())

# Q2. Find average salary department-wise
print(df.groupby("Dept")["Salary"].mean().reset_index())

# Count number of employees in each department
print(df.groupby("Dept")["Salary"].count())

# Apply multiple aggregations (sum, mean, max)
print(df.groupby("Dept")["Salary"].agg(['sum', 'max', 'min', 'mean']))

# Find average age in each department
print(df.groupby("Dept")["Age"].mean())
```

---

## 3.6 Pivot Table

A **pivot table** in Pandas is used to **summarize and aggregate data** (like an Excel pivot table). It helps you analyze data by grouping and applying functions like sum, mean, count, etc.

**Syntax:**

```python
pd.pivot_table(data, values, index, columns, aggfunc)
```

**Parameters:**

| Parameter | Meaning |
|---|---|
| `data` | DataFrame |
| `values` | Column to aggregate |
| `index` | Rows (grouping) |
| `columns` | Columns (optional grouping) |
| `aggfunc` | Function (sum, mean, count, etc.) |

**Dataset:**

```python
data = {
    "Name":   ["A", "B", "C", "A", "B", "C"],
    "Dept":   ["IT", "HR", "IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000, 48000]
}
```

```python
# 1. Simple Pivot Table (Sum)
pd.pivot_table(df, values="Salary", index="Dept", aggfunc="sum")

# 2. Pivot with Rows and Columns
pd.pivot_table(df, values="Salary", index="Dept", columns="Name", aggfunc="sum")

# 3. Multiple Aggregation
pd.pivot_table(df, values="Salary", index="Dept", aggfunc=["sum", "mean"])

# 4. Fill Missing Values
pd.pivot_table(df, values="Salary", index="Dept", columns="Name", fill_value=0)

# 5. Add Margins (Total)
pd.pivot_table(df, values="Salary", index="Dept", columns="Name", aggfunc="sum", margins=True)
```

**Code:**

```python
import pandas as pd

data = {
    "Name":   ["A", "B", "C", "A", "B", "C"],
    "Dept":   ["IT", "HR", "IT", "HR", "IT", "HR"],
    "Salary": [50000, 40000, 60000, 45000, 55000, 48000]
}
df = pd.DataFrame(data)
print(df)

print(pd.pivot_table(df, values="Salary", index="Dept", aggfunc="sum"))
print(pd.pivot_table(df, values="Salary", index="Dept", aggfunc=['sum', 'max', 'min']))
print(pd.pivot_table(df, values="Salary", index="Dept", columns="Name", aggfunc="sum"))
print(
    pd.pivot_table(df, values="Salary", index="Dept", columns="Name",
                   aggfunc="sum", margins=True, margins_name="Total")
)
```

---

# 4. Data Cleaning

## 4.1 What is Data Cleaning?

**Data Cleaning** (also called *Data Preprocessing*) is the process of **fixing, improving, and preparing raw data** so it becomes accurate, consistent, and ready for analysis.

In other words, data cleaning means: *"Removing errors, handling missing values, and making data usable."*

### Why Data Cleaning is Important?

- Raw data is often incomplete
- It may have errors or duplicates
- Analysis on dirty data gives wrong results

### Common Problems in Data

- Missing values (NaN / None)
- Duplicate records
- Wrong data types
- Inconsistent formats (e.g., "IT", "it", "It")
- Outliers (extreme values)
- Extra spaces / dirty text

### What we do in Data Cleaning

- Fill or remove missing values
- Remove duplicates
- Convert data types
- Standardize text
- Filter unwanted data
- Handle outliers

---

## 4.2 Handling Missing Values in Pandas

Missing values (NaN / None) ko handle karna data cleaning ka **most important part** hai.

**Sample Data:**

```python
data = {
    "EmpID":    [101, 102, 103, 104, 105, 106, 107, 108],
    "Name":     ["Amit", "Neha", "Raj", "Amit", None, "Sara", "John", "Neha"],
    "Dept":     ["IT", "HR", "IT", "IT", "HR", None, "Finance", "HR"],
    "Age":      [25, 30, np.nan, 28, 35, 29, np.nan, 30],
    "Salary":   [50000, 60000, 55000, 50000, np.nan, 62000, 70000, 60000],
    "City":     ["Patna", "Delhi", "Patna", "Patna", "Delhi", "Mumbai", None, "Delhi"],
    "JoinDate": ["2022-01-10", "2021-05-15", None, "2022-01-10", "2020-07-20", "2023-03-12",
                 "2021-11-01", "2021-05-15"]
}
```

### 1. Check Missing Values

**`df.isnull()`** – Ye DataFrame ke har cell ko check karta hai.

- Agar value missing hai → `True`
- Agar value present hai → `False`

**`df.isnull().sum()`** – Ye column-wise total missing values count karta hai.

```python
# Row-wise missing count
df.isnull().sum(axis=1)

# Total missing values in whole dataset
df.isnull().sum().sum()

# Check if any null exists
df.isnull().any()
```

### Questions

- **Q1.** Find rows having at least 1 missing value
- **Q2.** Find rows having exactly 2 missing values
- **Q3.** Remove rows having more than 1 missing value
- **Q4.** Get rows with NO missing values (clean data)
- **Q5.** Add a new column showing missing count

### Code

```python
import pandas as pd
import numpy as np

data = {
    "EmpID":    [101, 102, 103, 104, 105, 106, 107, 108],
    "Name":     ["Amit", "Neha", "Raj", "Amit", None, "Sara", "John", "Neha"],
    "Dept":     ["IT", "HR", "IT", "IT", "HR", None, "Finance", "HR"],
    "Age":      [25, 30, np.nan, 28, 35, 29, np.nan, 30],
    "Salary":   [50000, 60000, 55000, 50000, np.nan, 62000, 70000, 60000],
    "City":     ["Patna", "Delhi", "Patna", "Patna", "Delhi", "Mumbai", None, "Delhi"],
    "JoinDate": ["2022-01-10", "2021-05-15", None, "2022-01-10", "2020-07-20", "2023-03-12",
                 "2021-11-01", "2021-05-15"]
}
df = pd.DataFrame(data)

print(df)
print(df.isnull())
print(df.isnull().sum())
print(df.isnull().sum().sum())

# Q1. Find rows having at least 1 missing value
print(df[df.isnull().sum(axis=1) >= 1])

# Q2. Find rows having exactly 2 missing values
print(df[df.isnull().sum(axis=1) == 2])

# Q4. Get rows with NO missing values (clean data)
print(df[df.isnull().sum(axis=1) == 0])

# Q5. Add a new column showing missing count
df["Missing_count"] = df.isnull().sum(axis=1)
print(df)
```

> The PDF repeats this same section (sample data, questions and code) two more times on pages 35–36; the content is identical.

---

## 4.3 Fill Missing Values

Filling missing values means **replacing NaN with meaningful data** instead of deleting rows.

```python
# 1. Fill with Constant Value
df.fillna(0)

# 2. Fill Specific Column
df['Salary'] = df['Salary'].fillna(30000)

# 3. Fill with Mean (Average)
df['Salary'] = df['Salary'].fillna(df['Salary'].mean())

# 4. Fill with Median
df['Age'] = df['Age'].fillna(df['Age'].median())

# 5. Fill with Mode (Most Frequent Value)
df['City'] = df['City'].fillna(df['City'].mode()[0])

# 6. Forward Fill (Previous Value)
df.fillna(method='ffill')

# 7. Backward Fill (Next Value)
df.fillna(method='bfill')

# 8. Fill Multiple Columns Differently
df.fillna({
    'Age': df['Age'].mean(),
    'Salary': 0,
    'City': 'Unknown'
})

# 9. Fill in Original DataFrame
df.fillna(0, inplace=True)
```

> **Tip (newer pandas):** `fillna(method='ffill')` / `fillna(method='bfill')` are deprecated — use `df.ffill()` and `df.bfill()` instead.

**Dataset:**

```python
data = {
    "Name":   ["A", "B", "C", "D", "E"],
    "Age":    [25, np.nan, 30, 22, np.nan],
    "Salary": [50000, 40000, np.nan, 35000, np.nan],
    "City":   ["Patna", np.nan, "Delhi", "Mumbai", np.nan]
}
```

**Code:**

```python
import pandas as pd
import numpy as np

data = {
    "Name":   ["A", "B", "C", "D", "E"],
    "Age":    [25, np.nan, 30, 22, np.nan],
    "Salary": [50000, 40000, np.nan, 35000, np.nan],
    "City":   ["Patna", np.nan, "Delhi", "Mumbai", np.nan]
}
df = pd.DataFrame(data)
print(df)

d1 = df.fillna(0)
print(d1)

# df['Salary'] = df['Salary'].fillna(30000)
# print(df)
# df['Salary'] = df['Salary'].fillna(df['Salary'].mean())
# print(df)
# df.fillna(method='ffill', inplace=True)
# print(df)

d2 = df.fillna({
    'Age': df['Age'].mean(),
    'Salary': 0,
    'City': 'Unknown'
})
print(d2)
```

---

## 4.4 Handling Duplicate Data

```python
# 1. Check Duplicate Rows
df.duplicated()

# 2. Count duplicates
df.duplicated().sum()

# 3. Remove Duplicate Rows
df.drop_duplicates()

# 4. Original DataFrame me change karna
df.drop_duplicates(inplace=True)

# 5. Specific Columns ke basis par duplicate remove
#    Example: sirf Name aur City same ho to duplicate
df.drop_duplicates(subset=['Name', 'City'], inplace=True)

# 6. Keep First  (Default - first ko rakhta hai)
df.drop_duplicates(keep='first')

# 7. Keep Last
df.drop_duplicates(keep='last')

# 8. Remove All
df.drop_duplicates(keep=False)

# 9. Identify Duplicate Rows Only
df[df.duplicated()]

# 10. Remove Duplicates and Reset Index
df = df.drop_duplicates().reset_index(drop=True)
# Duplicate remove karta hai + index clean karta hai + updated DataFrame me store karta hai
```

**Dataset:**

```python
import pandas as pd

data = {
    'EmpID':  [101, 102, 103, 101, 104, 105, 102, 106, 107, 107],
    'Name':   ['Amit', 'Ravi', 'Sita', 'Amit', 'Neha', 'Raj', 'Ravi', 'John', 'Kiran', 'Kiran'],
    'Dept':   ['IT', 'HR', 'IT', 'IT', 'HR', 'Finance', 'HR', 'IT', 'Finance', 'Finance'],
    'Salary': [50000, 40000, 45000, 50000, 42000, 38000, 40000, 47000, 39000, 39000]
}
```

**Practice Questions:**

- Q1. Find duplicate rows
- Q2. Count duplicates
- Q3. Remove duplicates (keep first)
- Q4. Remove duplicates (keep last)
- Q5. Remove all duplicates (no repeat allowed)
- Q6. Remove duplicates based on EmpID only
- Q7. Remove duplicates + reset index

**Code:**

```python
import pandas as pd

data = {
    'EmpID':  [101, 102, 103, 101, 104, 105, 102, 106, 107, 107],
    'Name':   ['Amit', 'Ravi', 'Sita', 'Amit', 'Neha', 'Raj', 'Ravi', 'John', 'Kiran', 'Kiran'],
    'Dept':   ['IT', 'HR', 'IT', 'IT', 'HR', 'Finance', 'HR', 'IT', 'Finance', 'Finance'],
    'Salary': [50000, 40000, 45000, 50000, 42000, 38000, 40000, 47000, 39000, 39000]
}
df = pd.DataFrame(data)

"""
print(df)
print(df.duplicated())
print(df[df.duplicated()])
print(df.duplicated().sum())
# print(df.drop_duplicates())
# print(df.drop_duplicates(keep='last'))
print(df.drop_duplicates(keep=False).reset_index(drop=True))
"""

df.drop_duplicates(inplace=True)
print(df)
```

---

## 4.5 Standardizing Text (Dirty Text Cleaning)

```python
import pandas as pd

data = {
    'Name':   ['A@', 'B#', 'C'],
    'City':   ['delhi', ' DELHI', 'Mumabi'],
    'Gender': ['M', 'male', 'F'],
    'Salary': ['50000', 'abc', '-1000']
}
df = pd.DataFrame(data)
print(df)

print(df['City'].unique())

df['City'] = df['City'].str.upper()
print(df)
print(df['City'].unique())

df['City'] = df['City'].str.strip()
print(df)
print(df['City'].unique())

df['City'] = df['City'].replace(
    {
        'Delhii': 'Delhi',
        'Mumabi': 'Mumbai'
    }
)
print(df)

df['Name'] = df['Name'].str.replace('[^a-zA-Z ]', '', regex=True)
print(df)

df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
print(df)
```

---

## 4.6 Fix Data Types in DataFrame

Data type issues are very common in real datasets. For example:

- Numbers stored as string (`object`)
- Dates stored as text
- Boolean values stored as "Yes/No"

```python
# 1. Check Current Data Types
df.dtypes

# 2. Convert Numeric Data (String → int/float)
df['Salary'] = df['Salary'].astype(int)
df['Marks']  = df['Marks'].astype(float)
```

> **Note:** If data has errors (like "10k" or "abc"), use:
> ```python
> df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
> ```

```python
# 3. Convert Date Column
df['Date'] = pd.to_datetime(df['Date'])
# Handles formats like: 2024-01-01, 01/01/2024

# 4. Convert Boolean Data
df['Status'] = df['Status'].map({'Yes': True, 'No': False})

# 5. Convert Multiple Columns at Once
df = df.astype({
    'Age': 'int',
    'Salary': 'float',
    'Name': 'string'
})

# 6. Smart Auto Conversion
df = df.convert_dtypes()
# Note: Automatically assigns best possible data types

# 7. Convert Categorical Data
df['Department'] = df['Department'].astype('category')

# View Categories:
df['Department'].cat.categories

# View Categories code:
df['Department'].cat.codes
```

**DataSet:**

```python
data = {
    'Name':       ['Ram', 'Shyam', 'Amit', 'Ravi', 'Neha', 'Sita'],
    'Age':        [25, '30', None, 28, '27', 29],
    'Salary':     ['50,000', '60,000', '55,000', 'abc', '62,000', '52000'],
    'Marks':      [85, 90, '88', 76, None, 82],
    'Date':       ['01-01-2024', '2024/02/01', '03-01-2024', '2024-04-01', '05/01/2024', 'invalid_date'],
    'Status':     ['Yes', 'No', 'Yes', 'No', 'Yes', 'No'],
    'Department': ['IT', 'HR', 'IT', 'Sales', 'HR', 'IT']
}
```

**Code:**

```python
data = {
    'Name':       ['Ram', 'Shyam', 'Amit', 'Ravi', 'Neha', 'Sita'],
    'Age':        [25, '30', None, 28, '27', 29],
    'Salary':     ['50000', '60000', '55000', 'abc', '62000', '52000'],
    'Marks':      [85, 90, '88', 76, None, 82],
    'Date':       ['01-01-2024', '2024/02/01', '03-01-2024', '2024-04-01', '05/01/2024', 'invalid_date'],
    'Status':     ['Yes', 'No', 'Yes', 'No', 'Yes', 'No'],
    'Department': ['IT', 'HR', 'IT', 'Sales', 'HR', 'IT']
}
df = pd.DataFrame(data)
print(df)
print(df.dtypes)

# df['Salary'] = df['Salary'].astype(int)
df['Salary'] = pd.to_numeric(df['Salary'], errors='coerce')
print(df)

df['Date'] = pd.to_datetime(df['Date'], errors='coerce')
print(df)

df['Status'] = df['Status'].map({'Yes': True, 'No': False})
print(df)
print(df.dtypes)

df['Department'] = df['Department'].astype('category')
print(df.dtypes)
print(df['Department'].cat.categories)
print(df['Department'].cat.codes)
```

---

## 4.7 Splitting Columns in DataFrame

Splitting columns ka matlab hai **ek column ke data ko multiple columns me todna**.

**Use case:**

- Full name → First & Last name
- Email → username & domain
- Date → day, month, year

```python
# 1. Splitting Name
df[['First_Name', 'Last_Name']] = df['Name'].str.split(' ', expand=True)

# 2. Split by Comma (,)
df[['City_Name', 'Country']] = df['City'].str.split(',', expand=True)

# 3. Split Email
df[['Username', 'Domain']] = df['Email'].str.split('@', expand=True)

# 4. Split Date into Parts
df[['Day', 'Month', 'Year']] = df['Date'].str.split('-', expand=True)

# 5. Limit Split (max split control)
df['Name'].str.split(' ', n=1, expand=True)
```

**Dataset:**

```python
data = {
    'Name':  ['Ram Kumar', 'Shyam Singh', 'Amit Kumar Sharma'],
    'City':  ['Delhi,India', 'Patna,India', 'Mumbai,India'],
    'Email': ['ram@gmail.com', 'shyam@yahoo.com', 'amit@outlook.com'],
    'Date':  ['01-01-2024', '02-02-2024', '03-03-2024']
}
```

---

## 4.8 Merging Columns in DataFrame

Merging columns ka matlab hai **multiple columns ko combine karke ek naya column banana**.

**Use case:**

- First + Last name → Full name
- City + Country → Full address
- Salary + Bonus → Total salary

```python
# 1. Basic Example (Name Merge)
df['Full_Name'] = df['First_Name'] + " " + df['Last_Name']

# 2. Merge Without Space
df['Full_Name'] = df['First_Name'] + df['Last_Name']

# 3. Merge Multiple Columns
df['Address'] = df['City'] + ", " + df['Country']

# 4. Using agg()
df['Full_Name'] = df[['First_Name', 'Last_Name']].agg(' '.join, axis=1)

# 5. Convert to String
df['Total'] = df['Salary'].astype(str) + df['Bonus'].astype(str)
```

**Dataset:**

```python
data = {
    'First_Name': ['Ram', 'Shyam', 'Amit'],
    'Last_Name':  ['Kumar', 'Singh', 'Verma'],
    'City':       ['Delhi', 'Patna', 'Mumbai'],
    'Country':    ['India', 'India', 'India'],
    'Salary':     [50000, 60000, 55000],
    'Bonus':      [5000, 6000, 5500]
}
```

**Code:**

```python
import pandas as pd

data = {
    'First_Name': ['Ram', 'Shyam', 'Amit'],
    'Last_Name':  ['Kumar', 'Singh', 'Verma'],
    'City':       ['Delhi', 'Patna', 'Mumbai'],
    'Country':    ['India', 'India', 'India'],
    'Salary':     [50000, 60000, 55000],
    'Bonus':      [5000, 6000, 5500]
}
df = pd.DataFrame(data)
print(df)

df['Full_Name'] = df['First_Name'] + " " + df['Last_Name']
print(df)

df['Full_Name'] = df['First_Name'] + df['Last_Name']
print(df)

df['Total'] = df['Salary'].astype(str) + "," + df['Bonus'].astype(str)
print(df)

df['Address'] = df['City'] + ", " + df['Country']
print(df)
```

---

# 5. Sorting and Ranking

## 5.1 Sorting (Data ko arrange karna)

```python
# 1. Ascending (chhote se bada)
df.sort_values(by='Salary')

# Descending (bade se chhota)
df.sort_values(by='Salary', ascending=False)

# 2. Multiple Columns pe Sorting
df.sort_values(by=['Department', 'Salary'], ascending=[True, False])
# Pehle Department sort hoga
# Fir uske andar Salary high to low

# 3. Index ke basis par sorting
df.sort_index()

# 4. NaN Values ke saath Sorting
df.sort_values(by='Marks', na_position='last')

# 5. Top 3 Values
df.nlargest(3, 'Salary')

# 6. Bottom Values
df.nsmallest(2, 'Marks')

# 7. Top 5 highest paid employees
df.sort_values(by='Salary', ascending=False).head(5)
```

**Dataset:**

```python
data = {
    'EmpID':      [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Name':       ['Amit', 'Rahul', 'Sneha', 'Priya', 'Vikas', 'Neha', 'Arjun', 'Kiran', 'Pooja', 'Rohit'],
    'Department': ['IT', 'HR', 'IT', 'HR', 'Sales', 'IT', 'Sales', 'HR', 'IT', 'Sales'],
    'Salary':     [60000, 50000, 70000, 50000, 45000, 70000, 40000, 52000, 65000, 40000],
    'Marks':      [85, 90, np.nan, 88, 76, 95, 60, np.nan, 82, 70]
}
```

**Code:**

```python
import pandas as pd
import numpy as np

data = {
    'EmpID':      [101, 102, 103, 104, 105, 106, 107, 108, 109, 110],
    'Name':       ['Amit', 'Rahul', 'Sneha', 'Priya', 'Vikas', 'Neha', 'Arjun', 'Kiran', 'Pooja', 'Rohit'],
    'Department': ['IT', 'HR', 'IT', 'HR', 'Sales', 'IT', 'Sales', 'HR', 'IT', 'Sales'],
    'Salary':     [60000, 50000, 70000, 50000, 45000, 70000, 40000, 52000, 65000, 40000],
    'Marks':      [85, 90, np.nan, 88, 76, 95, 60, np.nan, 82, 70]
}
df = pd.DataFrame(data)
print(df)

print(df.sort_values(by="Salary"))
print(df.sort_values(by="Salary", ascending=False))
print(df.sort_values(by=['Department', 'Salary'], ascending=[True, False]))
print(df.sort_values(by='Marks', na_position='last'))
print(df.nlargest(3, 'Salary'))
print(df.nsmallest(3, 'Salary'))
print(df.sort_values(by='Salary', ascending=False).head(5))
```

## 5.2 Ranking

Ranking ka matlab hai **data ko position dena**.
Example: Highest salary = Rank 1, next = Rank 2

```python
# a. Default rank
df['Rank'] = df['Salary'].rank()
# Note: Default: ascending=True (chhota = rank 1)

# b. Highest Value ko Rank 1 banana
df['Rank'] = df['Salary'].rank(ascending=False)

# c. Ties (same value) ka case
df['Rank'] = df['Salary'].rank(method='dense', ascending=False)
```

| `method=` | Behaviour |
|---|---|
| `'dense'` | Same value ko same rank milega. Aur next rank skip nahi hoga |
| `'average'` | same value → average rank |
| `'min'` | same value → lowest rank, next skip |
| `'max'` | same value → highest rank |

```python
# d. Group-wise Ranking
df['Rank'] = df.groupby('Dept')['Salary'].rank(ascending=False, method='dense')

# e. Percentage Ranking
df['Percent_Rank'] = df['Salary'].rank(pct=True)

# f. Top N Rank Filter
df[df['Salary'].rank(ascending=False) <= 3]
```

**DataSet:**

```python
data = {
    'EmpID': [101,102,103,104,105,106,107,108,109,110,111,112],
    'Name':  ['Amit','Rahul','Sneha','Priya','Vikas','Neha','Arjun','Kiran','Pooja','Rohit','Ankit','Meena'],
    'Dept':  ['IT','HR','IT','HR','Sales','IT','Sales','HR','IT','Sales','HR','IT'],
    'Salary':[60000,50000,70000,50000,45000,70000,40000,52000,65000,40000,52000,65000],
    'Marks': [85,90,np.nan,88,76,95,60,np.nan,82,70,88,91]
}
```

**Code:**

```python
import pandas as pd
import numpy as np

data = {
    'EmpID': [101,102,103,104,105,106,107,108,109,110,111,112],
    'Name':  ['Amit','Rahul','Sneha','Priya','Vikas','Neha','Arjun','Kiran','Pooja','Rohit','Ankit','Meena'],
    'Dept':  ['IT','HR','IT','HR','Sales','IT','Sales','HR','IT','Sales','HR','IT'],
    'Salary':[60000,50000,70000,50000,45000,70000,40000,52000,65000,40000,52000,65000],
    'Marks': [85,90,np.nan,88,76,95,60,np.nan,82,70,88,91]
}
df = pd.DataFrame(data)
print(df)

df["Rank"] = df["Salary"].rank(method="dense")
print(df)

df["Rank"] = df["Salary"].rank(ascending=False, method="dense")
print(df)

df['Rank'] = df.groupby('Dept')['Salary'].rank(ascending=False, method='dense')
print(df)
```

---

# 6. DateTime Handling, Resampling, Rolling & Expanding

## 6.1 DateTime Handling

```python
# 1. String ko DateTime me Convert karna
df['Date'] = pd.to_datetime(df['Date'])

# 2. Agar format fix hai:
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')

# 3. Date se Parts Extract karna
df['Year']     = df['Date'].dt.year
df['Month']    = df['Date'].dt.month
df['Day']      = df['Date'].dt.day
df['Day_Name'] = df['Date'].dt.day_name()

# 4. Filtering by Date
df[df['Date'] > '2023-01-01']

# 5. Date Difference (Time Gap)
df['Days'] = (df['End_Date'] - df['Start_Date']).dt.days

# 6. Days nikalna:
df['Days'] = (df['End_Date'] - df['Start_Date']).dt.days

# 7. Current Date & Time
pd.Timestamp.now()

# 8. Date Offset (Add / Subtract Time)
df['Next_Week'] = df['Date'] + pd.Timedelta(days=7)
df['Prev_Day']  = df['Date'] - pd.Timedelta(days=1)
```

**DataSet:**

```python
data = {
    'EmpID': [101,102,103,104,105,106,107,108],
    'Name':  ['Amit','Neha','Ravi','Pooja','Karan','Sneha','Vikas','Anjali'],
    'Date': [
        '01-01-2023','05-01-2023','10-01-2023','15-02-2023',
        '20-02-2023','25-02-2023','01-03-2023','10-03-2023'
    ],
    'Start_Date': [
        '01-01-2023','02-01-2023','05-01-2023','10-02-2023',
        '15-02-2023','20-02-2023','25-02-2023','01-03-2023'
    ],
    'End_Date': [
        '05-01-2023','06-01-2023','15-01-2023','20-02-2023',
        '25-02-2023','28-02-2023','05-03-2023','15-03-2023'
    ]
}
```

**Code:**

```python
import pandas as pd

data = {
    'EmpID': [101,102,103,104,105,106,107,108],
    'Name':  ['Amit','Neha','Ravi','Pooja','Karan','Sneha','Vikas','Anjali'],
    'Date': [
        '01-01-2023','05-01-2023','10-01-2023','15-02-2023',
        '20-02-2023','25-02-2023','01-03-2023','10-03-2023'
    ],
    'Start_Date': [
        '01-01-2023','02-01-2023','05-01-2023','10-02-2023',
        '15-02-2023','20-02-2023','25-02-2023','01-03-2023'
    ],
    'End_Date': [
        '05-01-2023','06-01-2023','15-01-2023','20-02-2023',
        '25-02-2023','28-02-2023','05-03-2023','15-03-2023'
    ]
}
df = pd.DataFrame(data)
print(df)
print(df.dtypes)

df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
print(df.dtypes)

df['Start_Date'] = pd.to_datetime(df['Start_Date'], format='%d-%m-%Y')
df['End_Date']   = pd.to_datetime(df['End_Date'],   format='%d-%m-%Y')
print(df.dtypes)

df['Year']     = df['Date'].dt.year
df['Month']    = df['Date'].dt.month
df['Day']      = df['Date'].dt.day
df['Day_Name'] = df['Date'].dt.day_name()
print(df)

df['Next_Week'] = df['Date'] + pd.Timedelta(days=7)
print(df)

print(pd.Timestamp.now())
```

---

## 6.2 Resampling (Time-based Grouping)

**Dataset create karte hain (Sales Data):**

```python
import pandas as pd

data = {
    'Date': [
        '2023-01-01','2023-01-02','2023-01-05',
        '2023-02-01','2023-02-10','2023-02-15',
        '2023-03-01','2023-03-05','2023-03-20'
    ],
    'Sales': [100, 150, 200, 300, 250, 400, 500, 450, 600]
}
df = pd.DataFrame(data)
```

**Date ko DateTime me convert karna:**

```python
df['Date'] = pd.to_datetime(df['Date'], format='%d-%m-%Y')
```

**Date ko Index banana:**

```python
df.set_index('Date', inplace=True)
```

> **Note:** Resampling tabhi kaam karta hai jab Date **index** me ho.
>
> **Note:** Agar Date index me nahi hai:
> ```python
> df.resample('M', on='Date')['Sales'].sum()
> ```

**Important Frequencies:**

| Code | Meaning |
|---|---|
| `'D'` | Daily |
| `'W'` | Weekly |
| `'M'` | Monthly |
| `'Y'` | Yearly |

```python
# Monthly Resampling
monthly_sales = df.resample('M')['Sales'].sum()

# Yearly Resampling
yearly_sales = df.resample('Y')['Sales'].sum()

# Weekly Resampling
weekly_sales = df.resample('W')['Sales'].sum()

# Average (Mean) nikalna
monthly_avg = df.resample('M')['Sales'].mean()

# Multiple Aggregation
df.resample('M')['Sales'].agg(['sum', 'mean', 'max'])
```

**Code:**

```python
import pandas as pd

data = {
    'Date': [
        '2023-01-01','2023-01-02','2023-01-05',
        '2023-02-01','2023-02-10','2023-02-15',
        '2023-03-01','2023-03-05','2023-03-20'
    ],
    'Sales': [100, 150, 200, 300, 250, 400, 500, 450, 600]
}
df = pd.DataFrame(data)
print(df)

df['Date'] = pd.to_datetime(df['Date'])
print(df)

df.set_index('Date', inplace=True)
print(df)

monthly_sales = df.resample('ME')['Sales'].sum()
print(monthly_sales)

year_sales = df.resample('YE')['Sales'].sum()
print(year_sales)

monthly_avg = df.resample('ME')['Sales'].mean()
print(monthly_avg)

print(df.resample('ME')['Sales'].agg(['sum', 'mean', 'max']))

week_sales = df.resample('W')['Sales'].sum()
print(week_sales)
```

> **Tip (newer pandas ≥ 2.2):** month-end / year-end aliases are `'ME'` / `'YE'` (the old `'M'` / `'Y'` are deprecated) — which is why the code above uses `'ME'` and `'YE'`.

---

## 6.3 GroupBy and Resample Combination

- **GroupBy** → category ke basis par grouping (jaise store, city)
- **Resample** → time ke basis par grouping (daily, monthly, yearly)

Jab dono combine karte ho: *"Har category ke liye time-wise analysis"*

```python
data = {
    'date':  ['2024-01-01','2024-01-02','2024-01-10','2024-02-01','2024-02-05'],
    'store': ['A','A','B','A','B'],
    'sales': [100,150,200,130,220]
}
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
```

```python
# 1. Simple Resample
df.resample('M').sum()

# 2. GroupBy + Resample
df.groupby('store').resample('M').sum()
# Output: Store A ka monthly sales, Store B ka monthly sales

# 3. Reset Index (Readable Output)
df.groupby('store').resample('M').sum().reset_index()

# 4. Multiple Aggregations
df.groupby('store').resample('M').agg({
    'sales': ['sum', 'mean', 'max']
})
```

**Code:**

```python
import pandas as pd

data = {
    'date':  ['2024-01-01','2024-01-02','2024-01-10','2024-02-01','2024-02-05'],
    'store': ['A','A','B','A','B'],
    'sales': [100,150,200,130,220]
}
df = pd.DataFrame(data)
print(df)

df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
print(df)

print(df.groupby('store').resample('ME').sum())
```

---

## 6.4 Rolling

**Rolling** ka matlab: *fixed size ka window lekar calculation karna*.
Example: 3-day moving average

```python
df['rolling_avg'] = df['sales'].rolling(window=3).mean()
```

| Day | Sales | Rolling Avg |
|---|---|---|
| 1 | 100 | NaN |
| 2 | 200 | NaN |
| 3 | 300 | 200 |
| 4 | 400 | 300 |

**Common Rolling Functions:**

```python
df['sum'] = df['sales'].rolling(3).sum()
df['max'] = df['sales'].rolling(3).max()
df['std'] = df['sales'].rolling(3).std()
```

**Important Parameters:**

```python
df['avg'] = df['sales'].rolling(window=3, min_periods=1).mean()
```

- `window` → kitne records
- `min_periods` → minimum data chahiye calculation ke liye

**Dataset:**

```python
data = {
    'date': [
        '2024-01-01','2024-01-02','2024-01-03','2024-01-04','2024-01-05',
        '2024-01-06','2024-01-07','2024-01-08','2024-01-09','2024-01-10'
    ],
    'sales': [100, 200, 150, 300, 250, 400, 350, 500, 450, 550]
}
df = pd.DataFrame(data)

# Convert to datetime
df['date'] = pd.to_datetime(df['date'])

# Set index
df.set_index('date', inplace=True)
```

---

## 6.5 Expanding (Cumulative Window)

**Expanding (Cumulative Window)** Pandas ka ek simple but powerful concept hai — isme calculation **start se lekar current row tak** hoti hai.

**Expanding kya hota hai?** Har naye row ke saath window badhata (expand) jata hai. Means:

- 1st row → sirf 1 value
- 2nd row → 2 values
- 3rd row → 3 values
- … aur aise hi continue

```python
df['exp_sum'] = df['sales'].expanding().sum()
```

| Day | Sales | Expanding Sum |
|---|---|---|
| 1 | 100 | 100 |
| 2 | 200 | 300 |
| 3 | 300 | 600 |
| 4 | 400 | 1000 |

**Common Expanding Functions:**

```python
df['sum']  = df['sales'].expanding().sum()
df['mean'] = df['sales'].expanding().mean()
df['max']  = df['sales'].expanding().max()
df['min']  = df['sales'].expanding().min()
```

> **Note:** `min_periods` important hota hai — jab tak 2 values nahi milti → result **NaN**. Uske baad calculation start:
> ```python
> df['exp'] = df['sales'].expanding(min_periods=2).sum()
> ```

**Dataset:**

```python
data = {
    'date': [
        '2024-02-01','2024-02-02','2024-02-03','2024-02-04','2024-02-05',
        '2024-02-06','2024-02-07','2024-02-08','2024-02-09','2024-02-10'
    ],
    'sales': [120, 180, 160, 220, 200, 260, 300, 280, 350, 400]
}
df = pd.DataFrame(data)

# datetime convert
df['date'] = pd.to_datetime(df['date'])

# index set
df.set_index('date', inplace=True)
```

**Code:**

```python
import pandas as pd

data = {
    'date': [
        '2024-02-01','2024-02-02','2024-02-03','2024-02-04','2024-02-05',
        '2024-02-06','2024-02-07','2024-02-08','2024-02-09','2024-02-10'
    ],
    'sales': [120, 180, 160, 220, 200, 260, 300, 280, 350, 400]
}
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df.set_index('date', inplace=True)
print(df)

df['exp_sum'] = df['sales'].expanding(min_periods=2).sum()
print(df)

df['exp_mean'] = df['sales'].expanding().mean()
print(df)
```

---

# 7. Combining DataFrames

## 7.1 Why Data is Stored in Multiple DataFrames

Data ko multiple DataFrames me rakhna ek **smart design choice** hota hai — especially jab aap Pandas me kaam kar rahe ho. Ek hi jagah sab data rakhna easy lagta hai, lekin real-world me alag-alag DataFrames use karna zyada powerful hota hai.

**1. Data Organization (Structured Data)**
Alag-alag type ka data alag DataFrame me rakhte hain:

- `emp_df` → employee details
- `salary_df` → salary info
- `dept_df` → department

Isse data clean aur manageable rehta hai.

**2. Redundancy Avoid Karna**
Agar sab kuch ek hi DataFrame me rakhen:

- Data repeat hoga (duplicate values)
- Memory waste hogi

Multiple DataFrames = **No duplication**.

**3. Real-World Database Design**
Yeh concept database jaisa hota hai (**Normalization**):

- Employee table
- Orders table
- Products table

Baad me `merge()` karke combine kar lete hain.

**4. Performance Better Hoti Hai**
Chhote DataFrames:

- Fast processing
- Easy filtering
- Efficient memory usage

**5. Flexibility in Analysis**
Aap different combinations bana sakte ho.

---

## 7.2 Merge DataFrame — `merge()`

In Pandas, a **merge** operation is used to combine two DataFrames based on a common column (like **SQL JOIN**). It's one of the most important tools for data analysis.

**Why do we use `merge()`?**

- Combine data from multiple sources
- Perform database-like joins
- Handle relational data

**Syntax:**

```python
pd.merge(df1, df2, on='column_name', how='type')
```

**Important Parameters**

| Parameter | Meaning |
|---|---|
| `on` | common column |
| `left_on`, `right_on` | if column names differ |
| `how` | type of join |
| `suffixes` | handle duplicate column names |

**When columns are different:**

```python
pd.merge(df1, df2, left_on='emp_id', right_on='id')
```

**Merge on Multiple Columns:**

```python
pd.merge(df1, df2, on=['id', 'dept'])
```

**Why `suffixes` is needed:**
When duplicate column names exist, Pandas automatically adds:

- `_x` → from left DataFrame
- `_y` → from right DataFrame

```python
df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Amit', 'Neha', 'Rahul'],
    'salary': [40000, 50000, 44000]
})

df2 = pd.DataFrame({
    'id': [1, 2],
    'salary': [45000, 55000],
    'bonus': [5000, 7000]
})

result = pd.merge(df1, df2, on='id', suffixes=('_old', '_new'))
print(result)
```

**Output:**

```text
   id  name  salary_old  salary_new  bonus
0   1  Amit       40000       45000   5000
1   2  Neha       50000       55000   7000
```

### Types of Merge

| # | Join | Description | Code |
|---|---|---|---|
| 1 | **Inner Join** (default) | Returns only matching rows | `pd.merge(df1, df2, on='column_name', how='inner')` |
| 2 | **Left Join** | All rows from left + matched from right | `pd.merge(df1, df2, on='id', how='left')` |
| 3 | **Right Join** | All rows from right + matched from left | `pd.merge(df1, df2, on='id', how='right')` |
| 4 | **Outer Join** | All rows from both (NaN where no match) | `pd.merge(df1, df2, on='id', how='outer')` |

**Example:**

```python
import pandas as pd

df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Amit', 'Neha', 'Ravi']
})

df2 = pd.DataFrame({
    'id': [2, 3, 4],
    'salary': [50000, 60000, 70000]
})

result = pd.merge(df1, df2, on='id', how='inner')
print(result)
```

**Output:**

```text
   id  name  salary
0   2  Neha   50000
1   3  Ravi   60000
```

**Code:**

```python
import pandas as pd

df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Amit', 'Neha', 'Rahul'],
    'salary': [40000, 50000, 44000]
})

df2 = pd.DataFrame({
    'id': [1, 2],
    'salary': [45000, 55000],
    'bonus': [5000, 7000]
})

print(df1)
print(df2)
print(pd.merge(df1, df2, on='id', how='inner'))
print(pd.merge(df1, df2, on='id', how='left'))
print(pd.merge(df1, df2, on='id', how='right'))
print(pd.merge(df1, df2, on='id', how='outer'))
```

---

## 7.3 Join — `DataFrame.join()`

`join()` ka use do DataFrames ko combine karne ke liye hota hai, **mostly index ke basis par**.

**Simple word:** *"Dusre DataFrame ke columns ko apne DataFrame mein add karna, matching index ke according"*

**Syntax:**

```python
df1.join(df2, how='left', on=None, lsuffix='', rsuffix='')
```

**Important parameters:**

- `other` (df2) → jis DataFrame ko join karna hai
- `how` → join ka type
- `on` → column use karna hai (agar index nahi use karna)
- `lsuffix`, `rsuffix` → same column names handle karne ke liye

**Default behavior:**

- Index pe join karta hai
- Left join hota hai

```python
df1 = pd.DataFrame({
    'A': ['A0', 'A1', 'A2']
}, index=[1, 2, 3])

df2 = pd.DataFrame({
    'B': ['B0', 'B1', 'B2']
}, index=[1, 2, 3])

result = df1.join(df2)
print(result)
```

| `how=` | Code | Behaviour |
|---|---|---|
| `left` (default) | `df1.join(df2, how='left')` | df1 ke saare rows rahenge |
| `right` | `df1.join(df2, how='right')` | df2 ke saare rows rahenge |
| `inner` | `df1.join(df2, how='inner')` | Sirf matching index |
| `outer` | `df1.join(df2, how='outer')` | Dono dataframe ka union |

**Column ke basis pe join:**

```python
df1 = pd.DataFrame({
    'key': [1, 2, 3],
    'A': ['A0', 'A1', 'A2']
})

df2 = pd.DataFrame({
    'key': [1, 2, 3],
    'B': ['B0', 'B1', 'B2']
}).set_index('key')

result = df1.join(df2, on='key')
```

- `df1` ka column `key`
- `df2` ka index `key`

**Dataset:**

```python
df1 = pd.DataFrame({
    'id': [1, 2, 3],
    'name': ['Amit', 'Neha', 'Ravi']
})

df2 = pd.DataFrame({
    'id': [1, 2, 4],
    'salary': [40000, 50000, 60000]
})
```

```python
pd.merge(df1, df2, on='id')
# Note: No index setting needed

df1.set_index('id').join(df2.set_index('id'))
# Note: Pehle index set karna padega
```

---

## 7.4 Concat — `concat()`

`concat()` is used to **combine (stack)** DataFrames. It does **NOT** match data like `merge()` or `join()` — it simply adds data together.

- `merge()` → match columns
- `join()` → match index
- `concat()` → just combine data

**DataSet:**

```python
import pandas as pd

df1 = pd.DataFrame({
    'id': [1, 2],
    'name': ['Amit', 'Neha']
})

df2 = pd.DataFrame({
    'id': [3, 4],
    'name': ['Ravi', 'Pooja']
})
```

**1. Row-wise Concatenation**

```python
pd.concat([df1, df2])
```

```text
output:
id  name
1   Amit
2   Neha
3   Ravi
4   Pooja
```

**2. Column-wise Concatenation**

```python
pd.concat([df1, df2], axis=1)
```

```text
Output:
id  name   id  name
1   Amit   3   Ravi
2   Neha   4   Pooja
```

**3. Different Columns Case**

```python
df3 = pd.DataFrame({
    'id': [5, 6],
    'salary': [40000, 50000]
})

pd.concat([df1, df3])
```

```text
id  name  salary
1   Amit  NaN
2   Neha  NaN
5   NaN   40000
6   NaN   50000
```

### Important Parameters

**`ignore_index`**

```python
pd.concat([df1, df2], ignore_index=True)
# Resets index (0,1,2,...)
```

**`axis`**

- `axis=0` → row-wise (default)
- `axis=1` → column-wise

**`join`**

```python
pd.concat([df1, df3], join='inner')
```

- `join='outer'` (default) → sab columns (union)
- `join='inner'` → sirf common columns

**`keys`** — Har DataFrame ko ek label (key) assign karta hai

```python
result = pd.concat([df1, df2], keys=['First', 'Second'])
```

**`names=['Source']`**

```python
df1 = pd.DataFrame({'X': [1, 2], 'Y': [3, 4]})
df2 = pd.DataFrame({'X': [5, 6], 'Y': [7, 8]})

result = pd.concat([df1, df2], keys=['A', 'B'], names=['Source'])
```

**`sort`** — Columns ko sort kare ya nahi (mainly when columns mismatch)

```python
pd.concat([df1, df2], sort=True)
```

**`verify_integrity=True`** — By default, concat duplicate index allow karta hai:

```python
pd.concat([df1, df2], verify_integrity=True)
```

**Code:**

```python
import pandas as pd

df1 = pd.DataFrame({
    'id': [1, 2],
    'name': ['Amit', 'Neha']
})

df2 = pd.DataFrame({
    'id': [3, 4],
    'name': ['Ravi', 'Pooja']
})

df3 = pd.DataFrame({
    'id': [3, 4],
    'sal': [40000, 50000]
})

print(df1)
print(df2)
print(df3)

res = pd.concat([df1, df2])
print(res)

res = pd.concat([df1, df2], axis=1)
print(res)

res = pd.concat([df1, df3])
print(res)

res = pd.concat([df1, df3], join='inner')
print(res)

res = pd.concat([df1, df2], keys=['A', 'B'])
print(res)
```

### Quick Comparison

| Function | Matches on | Use |
|---|---|---|
| `merge()` | columns | SQL-like joins |
| `join()` | index | add columns by matching index |
| `concat()` | nothing — just stacks | combine rows / columns |

---

# 8. Reading & Writing Files

## 8.1 Different Ways to Read a CSV File in Pandas

```python
# 1. Normal Read
df = pd.read_csv('employees_50.csv')

# 2. Read First 5 Rows
df = pd.read_csv('employees_50.csv', nrows=5)

# 3. Read Specific Columns
df = pd.read_csv('employees_50.csv', usecols=['name', 'sal'])

# 4. Read with Index Column
df = pd.read_csv('employees_50.csv', index_col='empid')
# Note: empid ko index bana dega.

# 5. Read CSV in Chunks
for chunk in pd.read_csv('employees_50.csv', chunksize=10):
    print(chunk)

# 6. Read Only Selected Rows
df = pd.read_csv('employees_50.csv', skiprows=5)
# Note: CSV file ki starting ki 5 rows skip kar deta hai.

# 7. Read CSV Without Header
df = pd.read_csv('employees_50.csv', header=None)

# 8. Read and Convert Data Types
df = pd.read_csv(
    'employees_50.csv',
    dtype={'empid': int, 'sal': float}
)

# 9. Read CSV from Absolute Path
df = pd.read_csv(r'C:\Users\HP\Downloads\employees_50.csv')

# 10. Read with Custom Column Names
cols = ['A', 'B', 'C', 'D', 'E', 'F']
df = pd.read_csv('employees_50.csv', names=cols)

# 11. Read CSV Using Iterator
data = pd.read_csv('employees_50.csv', iterator=True)
print(data.get_chunk(5))

# 12. Read CSV and Handle Missing Values
df = pd.read_csv('employees_50.csv', na_values=['NA', 'null'])

# 13. Read CSV with Encoding
df = pd.read_csv('employees_50.csv', encoding='utf-8')
# Note: Special characters read karne ke liye.

# 14. Read CSV Using Delimiter
df = pd.read_csv('employees_50.csv', sep=',')
```

## 8.2 What is a Chunk?

Large DataFrame / CSV file ko **small-small parts me divide karke process karna**.

**Example:** Agar CSV me 1,00,00,000 rows hain, to pura file ek baar me load karna memory crash kar sakta hai. Isliye hum:

- 1000 rows
- 5000 rows
- 10000 rows

ke groups me data read karte hain. Isi groups ko **chunks** bolte hai.

**Why Use Chunks?**

- **Memory Efficient** — Large file RAM me ek saath load nahi hoti.
- **Faster Processing** — Part-by-part processing hoti hai.
- **Useful for Big Data** — Log files, Sales data, Employee records, ML datasets

**Syntax:**

```python
pd.read_csv('file.csv', chunksize=1000)
# Har chunk me 1000 rows hongi.
```

**Read Each Chunk:**

```python
for chunk in pd.read_csv('employees_50.csv', chunksize=10):
    print(chunk)
```

**Process Each Chunk:**

```python
for chunk in pd.read_csv('employees_50.csv', chunksize=10):
    print("Total Salary =", chunk['sal'].sum())
```

**Filter in Chunks:**

```python
for chunk in pd.read_csv('employees_50.csv', chunksize=10):
    result = chunk[chunk['sal'] > 60000]
    print(result)
```

---

## 8.3 How to Write Data in an Excel File

```bash
pip install openpyxl
```

> Must install the `openpyxl` package.

DataFrame ko Excel file me write/save karna — for this purpose we have the `to_excel()` method.

**Syntax:**

```python
df.to_excel(
    excel_writer,
    sheet_name='Sheet1',
    na_rep='',
    float_format=None,
    columns=None,
    header=True,
    index=True,
    index_label=None
)
```

**Important parameters:**

| Parameter | Meaning |
|---|---|
| `excel_writer` | file ka naam/path |
| `sheet_name` | sheet ka naam |
| `index=False` | index column save nahi karega |
| `columns=['name','age']` | selected columns save karega |
| `header=False` | column names hide karega |
| `na_rep='NA'` | missing values ko replace karega |

**Commonly used syntax:**

```python
df.to_excel("file_name.xlsx", index=False)
```

**Example:**

```python
data = {
    'name': ['Rahul', 'Amit', 'Neha'],
    'age':  [25, 30, None],
    'city': ['Patna', 'Delhi', 'Kolkata']
}
df = pd.DataFrame(data)

df.to_excel("student.xlsx", index=False)
```

**Specific sheet name:**

```python
df.to_excel("student.xlsx", sheet_name="EmpData", index=False)
```

**Specific column names ke sath:**

```python
df.to_excel("student.xlsx", columns=['name', 'age'], index=False)
```

**No heading with NaN replacement:**

```python
df.to_excel(
    "student.xlsx",
    header=False,
    na_rep='NA',
    index=False
)
```

## 8.4 Writing Multiple DataFrames in One Excel File

Pandas provides the `to_excel()` function to save a DataFrame into an Excel file. If you want to store **multiple DataFrames in the same Excel file**, use `pd.ExcelWriter()`.

`ExcelWriter()` acts as a **container** that allows multiple DataFrames to be written into different sheets or different positions in the same sheet.

**Syntax:**

```python
with pd.ExcelWriter("file_name.xlsx") as writer:
    dataframe1.to_excel(writer, sheet_name="Sheet1")
    dataframe2.to_excel(writer, sheet_name="Sheet2")
```

**Parameters:**

| Parameter | Meaning |
|---|---|
| `writer` | Excel file object where data will be stored |
| `sheet_name` | Name of the Excel sheet |
| `index=False` | Removes index values from Excel |
| `startrow` | Specifies the starting row position |
| `startcol` | Specifies the starting column position |

**Example:**

```python
# First DataFrame
df1 = pd.DataFrame({
    'Name': ['Rahul', 'Amit', 'Riya'],
    'Age':  [25, 30, 24]
})

# Second DataFrame
df2 = pd.DataFrame({
    'Product': ['Laptop', 'Phone', 'Tablet'],
    'Price':   [50000, 20000, 15000]
})

# Third DataFrame
df3 = pd.DataFrame({
    'City':       ['Delhi', 'Patna', 'Mumbai'],
    'Population': [3000000, 2000000, 5000000]
})
```

**Method 1: Multiple DataFrames in Different Sheets**

```python
with pd.ExcelWriter("data.xlsx") as writer:
    df1.to_excel(
        writer,
        sheet_name='Employees',
        index=False
    )
    df2.to_excel(
        writer,
        sheet_name='Products',
        index=False
    )
    df3.to_excel(
        writer,
        sheet_name='Cities',
        index=False
    )

print("File created successfully")
```

**Method 2: Multiple DataFrames on Same Sheet**

```python
df1 = pd.DataFrame({
    'A': [1, 2, 3]
})

df2 = pd.DataFrame({
    'B': [10, 20, 30]
})

with pd.ExcelWriter("same_sheet.xlsx") as writer:
    df1.to_excel(
        writer,
        sheet_name='Data',
        startrow=0,
        startcol=0,
        index=False
    )
    df2.to_excel(
        writer,
        sheet_name='Data',
        startrow=0,
        startcol=4,
        index=False
    )
```

---

# 9. Window Functions in Pandas

Window functions **cumulative ya rolling calculations** ke liye use hote hain. Ye SQL ke window functions jaise kaam karte hain aur row-wise calculations karte hue previous rows ka context use kar sakte hain.

**Common Functions:**

`cumsum()` · `cummax()` · `cummin()` · `cumprod()` · `rank()` · `cumcount()` · `rolling()` · `expanding()` · `shift()`

### 1. `cumsum()` → Cumulative Sum
Har row tak ka running total calculate karta hai.

```python
df = pd.DataFrame({
    'sales': [100, 200, 150, 300]
})
df['running_total'] = df['sales'].cumsum()
print(df)
```

### 2. `cummax()` → Running Maximum
Ab tak ka sabse bada value.

```python
df = pd.DataFrame({
    'marks': [40, 70, 55, 90, 80]
})
df['max_till_now'] = df['marks'].cummax()
```

### 3. `cummin()` → Running Minimum
Ab tak ka smallest value.

```python
df['min_till_now'] = df['marks'].cummin()
```

### 4. `cumprod()` → Cumulative Product
Previous values ko multiply karta chalta hai.

### 5. `rank()`
Ranking provide karta hai.

```python
df = pd.DataFrame({
    'salary': [40000, 70000, 50000, 90000]
})
df['rank'] = df['salary'].rank()
df['rank'] = df['salary'].rank(ascending=False)
```

### 6. `cumcount()`
Group ke andar row count deta hai.

```python
df = pd.DataFrame({
    'dept': ['IT', 'IT', 'HR', 'HR', 'HR']
})
df['count'] = df.groupby('dept').cumcount()
```

### 7. `rolling()`
Fixed-size window banata hai.

```python
df = pd.DataFrame({
    'sales': [100, 200, 300, 400]
})
df['avg'] = df['sales'].rolling(2).mean()
```

### 8. `expanding()`
Starting se current row tak calculation karta hai.

```python
df['sum'] = df['sales'].expanding().sum()
```

### 9. `shift()`
Rows ko up/down shift karta hai.

```python
df['previous'] = df['sales'].shift(1)
```

**Difference from previous:**

```python
df['diff'] = df['sales'] - df['sales'].shift(1)
```

**Code:**

```python
df = pd.DataFrame({
    'sales': [100, 200, 50, 300]
})
df['running_total'] = df['sales'].cumsum()
df['running_max']   = df['sales'].cummax()
df['running_min']   = df['sales'].cummin()
df['running_prod']  = df['sales'].cumprod()
print(df)
```

---

# 10. Pandas + SQL (MySQL)

## 10.1 Loading Data from SQL to DataFrame

```python
pd.read_sql()          # query ya table dono
pd.read_sql_query()    # sirf query
pd.read_sql_table()    # sirf table
```

**We use the MySQL database.**

MySQL ke saath `read_sql()` use karne ke liye **Pandas + MySQL connector** chahiye.

**Package install karo:**

```bash
pip install pymysql
```

**Connection object create karo:**

```python
conn = pymysql.connect(
    host='localhost',
    user='root',
    password='myparents',
    database='bank'
)
```

| Argument | Meaning |
|---|---|
| `host='localhost'` | MySQL server kahan chal raha hai. `localhost` → aapke computer par hi. Agar dusre system par ho: `host='192.168.1.20'` |
| `user='root'` | MySQL username. Default MySQL user aksar `root` hota hai. |
| `password='myparents'` | MySQL login password. |
| `database='bank'` | Kaunsi database use karni hai. MySQL me pehle database hona chahiye. |

## 10.2 How to Read Data from MySQL

```python
# 1. Puri table read karna
df = pd.read_sql(
    "SELECT * FROM emp1",
    conn
)
print(df)

# 2. Specific columns read karna
df = pd.read_sql(
    "SELECT name,sal FROM emp1",
    conn
)
print(df)

# 3. WHERE condition ke saath
df = pd.read_sql(
    "SELECT * FROM emp1 WHERE sal > 60000",
    conn
)
print(df)

# 4. JOIN ke saath
df = pd.read_sql(
    """
    SELECT e.name, d.dept_name
    FROM employee e
    JOIN department d
    ON e.department = d.dept_name
    """,
    conn
)
print(df)

# 5. Subquery ke saath
df = pd.read_sql(
    """
    SELECT *
    FROM employee
    WHERE salary >
    (
        SELECT AVG(salary)
        FROM employee
    )
    """,
    conn
)
print(df)
```

**Code:**

```python
import pandas as pd
import pymysql

conn = pymysql.connect(
    host='localhost',
    user='root',
    password='myparents',
    database='bank'
)
print("Connection Done")

df = pd.read_sql("select * from emp1", conn)
print(df)
print(df['name'])

df1 = pd.read_sql("select empid,name,sal from emp1", conn)
print(df1)

df2 = pd.read_sql("select * from emp1 where address='Patna'", conn)
print(df2)
```

## 10.3 Using SQLAlchemy

```bash
pip install sqlalchemy
```

```python
import sqlalchemy as sqla

engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)
```

```text
mysql      → database type
pymysql    → driver
root       → username
myparents  → password
localhost  → MySQL same system par chal raha hai
bank       → database name
```

**`read_sql_query()`** — sirf SQL query ke liye:

```python
df = pd.read_sql_query(
    "SELECT * FROM employee",
    engine
)
```

**`read_sql_table()`**

```python
df = pd.read_sql_table(
    "emp1",
    engine
)
```

**Parameterized query (user input):**

```python
import pandas as pd
import sqlalchemy as sqla

engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)

salary = int(input("Enter Sal:"))

query = sqla.text(
    "SELECT * FROM emp1 WHERE sal > :salary"
)

df = pd.read_sql(
    query,
    engine,
    params={"salary": salary}
)
print(df)
```

**Large data chunks me read karna:**

```python
engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)

for chunk in pd.read_sql(
        "SELECT * FROM emp1",
        engine,
        chunksize=5):
    print(chunk)
```

**Code:**

```python
import sqlalchemy as sqla
import pandas as pd

engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)

"""
df = pd.read_sql_table(
    "emp1",
    engine
)
print(df)

for chunk in pd.read_sql("SELECT * FROM emp1", engine, chunksize=5):
    print(chunk)
"""

salary = int(input("Enter Sal:"))

query = sqla.text(
    "SELECT * FROM emp1 WHERE sal > :salary"
)

df = pd.read_sql(
    query,
    engine,
    params={"salary": salary}
)
print(df)
```

---

## 10.4 How to Write a DataFrame to SQL

```python
# MySQL Connection
import pandas as pd
import sqlalchemy as sqla

engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)

# DataFrame creation
df = pd.DataFrame({
    "id":     [101, 102, 103],
    "name":   ["Amit", "Rahul", "Priya"],
    "salary": [50000, 60000, 55000]
})

# DataFrame ko MySQL Table me write kare
df.to_sql(
    name="employee",
    con=engine,
    if_exists="replace",
    index=False
)
```

### `if_exists` Options

| Option | Behaviour | Code |
|---|---|---|
| `replace` | Purani table delete karke nayi create karta hai. | `df.to_sql("employee", engine, if_exists="replace", index=False)` |
| `append` | Naya data existing table me add karta hai. | `df.to_sql("employee", engine, if_exists="append", index=False)` |
| `fail` | Agar table pehle se exist karti hai to error deta hai. | `df.to_sql("employee", engine, if_exists="fail", index=False)` |

## 10.5 How to Write a DataFrame to SQL in Chunks

Agar DataFrame bahut bada hai (10,000+, 1 lakh+, ya millions of rows), to normal `to_sql()` slow ho sakta hai. Performance improve karne ke liye **`chunksize`** aur **`method='multi'`** use karna chahiye.

**Dataset (IPL matches):**

```python
import pandas as pd

data = {
    'season':   [2022,2022,2022,2023,2023,2023,2024,2024,2024,2024,
                 2025,2025,2025,2025,2025],
    'match_id': [101,102,103,104,105,106,107,108,109,110,
                 111,112,113,114,115],
    'team1':    ['CSK','MI','RCB','KKR','CSK',
                 'MI','RCB','CSK','KKR','MI',
                 'RR','GT','LSG','CSK','MI'],
    'team2':    ['MI','RCB','CSK','MI','RCB',
                 'KKR','MI','GT','RR','LSG',
                 'CSK','MI','RCB','KKR','GT'],
    'toss_winner':   ['CSK','RCB','RCB','MI','CSK',
                      'KKR','MI','GT','RR','MI',
                      'RR','GT','RCB','CSK','GT'],
    'toss_decision': ['bat','field','field','bat','bat',
                      'field','bat','field','bat','field',
                      'bat','field','bat','field','bat'],
    'winner':   ['CSK','MI','RCB','KKR','CSK',
                 'KKR','RCB','GT','RR','MI',
                 'RR','GT','LSG','CSK','MI'],
    'player_of_match': ['Dhoni','Rohit','Kohli','Russell','Jadeja',
                        'Surya','Maxwell','Gill','Buttler','Bumrah',
                        'Samson','Gill','Rahul','Gaikwad','Hardik'],
    'venue':    ['Wankhede','Chinnaswamy','Chepauk','Eden Gardens','Chepauk',
                 'Wankhede','Chinnaswamy','Chepauk','Eden Gardens','Wankhede',
                 'Jaipur','Ahmedabad','Lucknow','Chepauk','Wankhede']
}
df = pd.DataFrame(data)
print(df)
```

**Write in chunks:**

```python
import pandas as pd
import sqlalchemy as sqla      # fixed: original had "import sqlalchemy sqla"

engine = sqla.create_engine(
    "mysql+pymysql://root:myparents@localhost/bank"
)

df.to_sql(
    "ipl",
    con=engine,
    if_exists="append",
    index=False,
    chunksize=5,
    method="multi"
)
```

**Parameters:**

- `chunksize=5` → Ek baar me 5 rows insert hongi. Memory aur speed dono better rehte hain.
- `method='multi'` → Multiple rows ko ek hi INSERT statement me bhejta hai. Kaafi faster hota hai.

**Bahut Large Dataset (1 Lakh+ Rows):**

```python
df.to_sql(
    "ipl",
    engine,
    if_exists="append",
    index=False,
    chunksize=5000,
    method="multi"
)
```

**Data Type Control Karna**

Kabhi-kabhi Pandas galat datatype bana deta hai. Tab manually specify kar sakte ho:

```python
from sqlalchemy.types import Integer, String

df.to_sql(
    "employee",
    engine,
    if_exists="replace",
    index=False,
    dtype={
        "id": Integer(),
        "name": String(100)
    }
)
```

---

# 11. Sales Data Analysis Project

A 6-day practice project on a single **sales dataset** (20 orders). Every day uses the same data; Day 5 and Day 6 use a version with the `date` column spread over Jan–Apr 2026.

## 11.0 The Dataset

```python
import pandas as pd

data = {
    'order_id': [1001,1002,1003,1004,1005,1006,1007,1008,1009,1010,
                 1011,1012,1013,1014,1015,1016,1017,1018,1019,1020],
    'date': ['2026-01-01','2026-01-02','2026-01-03','2026-01-04','2026-01-05',
             '2026-01-06','2026-01-07','2026-01-08','2026-01-09','2026-01-10',
             '2026-01-11','2026-01-12','2026-01-13','2026-01-14','2026-01-15',
             '2026-01-16','2026-01-17','2026-01-18','2026-01-19','2026-01-20'],
    'customer': ['Amit','Neha','Ravi','Pooja','Karan',
                 'Sneha','Vikas','Anjali','Rahul','Priya',
                 'Aman','Ritika','Sohan','Nisha','Arjun',
                 'Meena','Rohit','Kavya','Deepak','Simran'],
    'product': ['Laptop','Mouse','Keyboard','Monitor','Printer',
                'Laptop','Mouse','Keyboard','Monitor','Printer',
                'Laptop','Mouse','Keyboard','Monitor','Printer',
                'Laptop','Mouse','Keyboard','Monitor','Printer'],
    'category': ['Electronics','Accessories','Accessories','Electronics','Electronics',
                 'Electronics','Accessories','Accessories','Electronics','Electronics',
                 'Electronics','Accessories','Accessories','Electronics','Electronics',
                 'Electronics','Accessories','Accessories','Electronics','Electronics'],
    'city': ['Delhi','Mumbai','Patna','Kolkata','Delhi',
             'Mumbai','Patna','Kolkata','Delhi','Mumbai',
             'Patna','Kolkata','Delhi','Mumbai','Patna',
             'Kolkata','Delhi','Mumbai','Patna','Kolkata'],
    'quantity': [2,5,3,1,2,
                 1,4,2,3,1,
                 2,6,4,2,1,
                 3,5,2,1,2],
    'price': [55000,500,1500,12000,8000,
              60000,550,1600,12500,8500,
              58000,600,1700,13000,9000,
              62000,650,1800,13500,9500],
    'discount': [5000,50,100,1000,500,
                 4000,40,120,1500,600,
                 4500,60,150,1200,700,
                 5500,70,180,1300,800],
    'payment_mode': ['UPI','Cash','Card','UPI','Card',
                     'Cash','UPI','Card','Cash','UPI',
                     'Card','Cash','UPI','Card','Cash',
                     'UPI','Card','Cash','UPI','Card']
}
```

**Columns:** `order_id`, `date`, `customer`, `product`, `category`, `city`, `quantity`, `price`, `discount`, `payment_mode`

---

## 11.1 Day 1 — Basic Aggregations

### Questions

1. Find the total quantity sold.
2. Calculate the total sales amount.
3. Find the average product price.
4. Which product has the maximum price?
5. Which product has the minimum price?
6. Calculate the total discount given.
7. Count the total number of unique customers.
8. Count the total number of unique cities.
9. How many orders were placed?
10. Find the total number of orders in the Electronics category.

### Code

```python
df = pd.DataFrame(data)
print(df)

# Find the total quantity sold.
print("Total 'quantity'=", df['quantity'].sum())

# Calculate the total sales amount.
df['sales_amt'] = (df['quantity'] * df['price']) - df['discount']
print(df)
print("Total sales ammount=", df['sales_amt'].sum())

print("Avearage product price=", df['price'].mean())

# Which product has the maximum price?
row = df.nlargest(1, "price")
print(row[['product', 'price']])

# Count the total number of unique customers.
print(df['customer'].nunique())
```

---

## 11.2 Day 2 — Filtering

### Questions

```text
Display the data for Delhi city only.
Print the records where quantity is greater than 3.
Show the products with price greater than 10000.
Display the records with UPI payment mode.
Print all orders for the Laptop product.
Show the records where discount is greater than 1000.
Display the records for Mumbai city with Cash payment mode.
Print the data for the Accessories category.
Show the records where quantity is between 2 and 5.
Count the total orders for the Printer product.
```

### Code

```python
df = pd.DataFrame(data)
print(df)

# Display the data for Delhi city only.
print(df[df['city'] == 'Delhi'])

# Print the records where quantity is greater than 3.
print(df[df['quantity'] > 3])

# Show the products with price greater than 10000.
df1 = df[df['price'] > 10000]
print(df1[['product', 'price']])

# Display the records with UPI payment mode.
print(df[df['payment_mode'] == 'UPI'])

# Print all orders for the Laptop product.
print(df[df['product'] == 'Laptop'])

# Display the records for Mumbai city with Cash payment mode.
print(df[(df['city'] == 'Mumbai') & (df['payment_mode'] == 'Cash')])
```

---

## 11.3 Day 3 — Sorting & GroupBy

### Questions

```text
Price ascending order me sort karo.
Quantity descending order me sort karo.
Discount ke basis par top 5 records show karo.
Highest sales wale 3 orders print karo.
Customer name alphabetically sort karo.
City-wise total sales find karo.
Category-wise average price find karo.
Product-wise total quantity sold calculate karo.
Payment mode-wise total sales calculate karo.
City-wise maximum discount find karo.
Category-wise total quantity sold find karo.
Product-wise average discount calculate karo.
Customer-wise total purchase amount find karo.
City-wise order count find karo.
Payment mode-wise average quantity sold find karo.
```

### Code

```python
df = pd.DataFrame(data)
df['sales'] = (df['price'] * df['quantity']) - df['discount']
print(df)

# Price ascending order me sort karo.
print(df.sort_values('price'))

# Quantity descending order me sort karo.
print(df.sort_values('quantity', ascending=False))

# Discount ke basis par top 5 records show karo.
print(df.nlargest(5, 'discount'))

# Highest sales wale 3 orders print karo.
print(df.nlargest(3, 'sales'))

# Customer name alphabetically sort karo.
print(df.sort_values('customer'))

# City-wise total sales find karo.
print(df.groupby('city')['sales'].sum())

# Category-wise average price find karo.
print(df.groupby('category')['price'].mean())

# Product-wise total quantity sold calculate karo.
print(df.groupby('product')['quantity'].sum())
```

---

## 11.4 Day 4 — New Columns & `apply()`

### Questions

```python
"""
Create a new column sales_amount:
df['sales_amount'] = (df['price'] * df['quantity']) - df['discount']
Calculate the final amount for each order.
Add a GST column (18% GST).
Calculate the net amount after GST.
Create a sales category column:
High (>50000)
Medium (>10000)
Low (<10000)
"""
```

### Code

```python
df = pd.DataFrame(data)
print(df)

df['sales_amount'] = (df['price'] * df['quantity']) - df['discount']
print(df)

# Calculate the final amount for each order.
print(df[['order_id', 'sales_amount']])

# Add a GST column (18% GST).
df['gst'] = df['price'] * 18 / 100
print(df)

# Net amount after GST
df['net_amnt'] = df['price'] + df['gst']
print(df)

# Sales category column
def cat(x):
    if x >= 50000:
        return 'High'
    elif x >= 10000:
        return 'Medium'
    else:
        return 'Low'

df['status'] = df['net_amnt'].apply(cat)
print(df)
```

---

## 11.5 Day 5 — Date-based Analysis

For Day 5 the `date` column is changed so orders span several months:

```python
'date': ['2026-01-01','2026-01-02','2026-01-03','2026-01-04','2026-01-05',
         '2026-01-06','2026-01-07','2026-01-08','2026-01-09','2026-01-10',
         '2026-02-11','2026-02-12','2026-02-13','2026-02-14','2026-02-15',
         '2026-03-16','2026-03-17','2026-03-18','2026-04-19','2026-04-20'],
```

*(All other columns are the same as in 11.0.)*

### Questions

```text
Find the total sales for the month of January.
Find the daily sales trend.
On which date were the highest sales recorded?
Find all weekend orders.
Calculate the sales for the first 10 days.
Find the top 3 customers by purchase amount.
Which product was sold the most?
In which city were the highest sales recorded?
Which product received the highest discount?
Find the correlation between quantity and price.
```

### Code

```python
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df['sales'] = (df['price'] * df['quantity']) - df['discount']
print(df)

# Find the total sales for the month of January.
jan_sal = df[df['date'].dt.month == 1]
print(jan_sal['sales'].sum())

# Find the daily sales trend.
print(df.groupby('date')['sales'].sum())

# On which date were the highest sales recorded?
print(df.nlargest(1, 'sales')[['date', 'sales']])

# Find all weekend orders.
weekend = df[df['date'].dt.dayofweek >= 5]
print(weekend)

# Calculate the sales for the first 10 days.
first10 = df[df['date'].dt.day <= 10]
print(first10)
```

---

## 11.6 Day 6 — Revision

Day 6 in the PDF uses the **same Day-5 dataset, the same 10 questions and the same code** (pages 97–100), i.e. a repeat for revision:

```text
Find the total sales for the month of January.
Find the daily sales trend.
On which date were the highest sales recorded?
Find all weekend orders.
Calculate the sales for the first 10 days.
Find the top 3 customers by purchase amount.
Which product was sold the most?
In which city were the highest sales recorded?
Which product received the highest discount?
Find the correlation between quantity and price.
```

```python
df = pd.DataFrame(data)
df['date'] = pd.to_datetime(df['date'])
df['sales'] = (df['price'] * df['quantity']) - df['discount']
print(df)

# Find the total sales for the month of January.
jan_sal = df[df['date'].dt.month == 1]
print(jan_sal['sales'].sum())

# Find the daily sales trend.
print(df.groupby('date')['sales'].sum())

# On which date were the highest sales recorded?
print(df.nlargest(1, 'sales')[['date', 'sales']])

# Find all weekend orders.
weekend = df[df['date'].dt.dayofweek >= 5]
print(weekend)

# Calculate the sales for the first 10 days.
first10 = df[df['date'].dt.day <= 10]
print(first10)
```

> Questions 6–10 of Day 5/6 (top 3 customers, most-sold product, top city, highest discount product, correlation between quantity and price) are listed in the PDF but **no solution code is given** for them.

---

*End of notes.*