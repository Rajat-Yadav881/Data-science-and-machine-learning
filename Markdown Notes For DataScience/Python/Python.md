# Python vs C++ — Revision Notes

## Python
- General-purpose, high-level, **interpreted** language
- Created by **Guido van Rossum** in **1989** (Netherlands), released **1991**
- **Dynamically typed** — no need to declare variable types
- Simple syntax, uses **indentation** instead of braces/semicolons
- **Automatic garbage collection**
- Highly **portable** — same code runs across OS without recompilation
- Doesn't support method overloading (dynamically typed → methods are polymorphic by default)
- No access modifiers (no public/private/protected)
- Applications: Web dev, ML/AI, Data Science, IoT, automation, scripting

## C++
- **Middle-level**, case-sensitive, **object-oriented**, **compiled** language
- Created by **Bjarne Stroustrup** at **Bell Labs**
- **Statically typed** — variables must be declared with a type
- **Compiled to machine code** → faster execution
- **Manual memory management** (uses pointers, no garbage collection)
- **Not portable** — must recompile for different OS
- Extension of C; supports OOP (encapsulation via public/private/protected)
- Applications: Embedded systems, device drivers, game engines, OS utilities, performance-critical software

## Key Comparison Table

| Aspect | Python | C++ |
|---|---|---|
| Execution | Interpreted | Compiled |
| Typing | Dynamic | Static |
| Portability | High | Low (needs recompilation) |
| Garbage Collection | Automatic | Manual |
| Syntax | Simple, readable | Complex (braces, semicolons) |
| Performance | Slower | Faster |
| OOP | Object-oriented (no access modifiers) | True OOP with encapsulation |
| Best for | ML, web dev, scripting | Systems programming, embedded, performance-critical apps |

## Quick Memory Hook
- **Python** = easy + flexible + slow
- **C++** = strict + fast + manual control



# Python Interpreter — Quick Revision

- Python is an **interpreter-based** language (executes statement-by-statement)
- Executable location: `/usr/bin/` (Linux), `C:\python311` (Windows)

## How It Works
1. **Translator** checks syntax → generates intermediate **byte code**
2. **Python Virtual Machine (PVM)** converts byte code → native binary → executes it

![Alt text](/images/Python_Intr.png)

## Two Modes of Execution

| Mode | Description |
|---|---|
| **Interactive Mode** | `>>>` prompt appears; works on **REPL** (Read-Evaluate-Print-Loop); one command at a time |
| **Scripting Mode** | Instructions saved in a `.py` file; run via `python filename.py` |

## Interactive Mode
- Exit using `Ctrl+D` (Linux) / `Ctrl+Z` (Windows), or type `quit()`
- Standard shell lacks auto-completion/history — use **IPython** or **bpython** for extra features

## Scripting Mode
- Script executed in one go, but **internally still line-by-line**
- Unlike compiled languages (e.g., Java), Python does **not** require the entire code to be error-free before running
- Statements **before an error execute normally**; execution stops only when the error line is reached (proves Python is interpreted, not compiled)

## Key Takeaway
Python ≠ fully compiled beforehand — errors are caught **at runtime**, only when that line executes.

# Python Syntax — Quick Revision

## Modes of Programming
| Mode | Description |
|---|---|
| **Interactive Mode** | Invoke via `python3`; `>>>` prompt; type & execute commands one at a time |
| **Script Mode** | Write code in a `.py` file; run via `python3 filename.py` |

- Script can be made executable on Linux using `#!/usr/bin/python3` shebang + `chmod +x file.py` + `./file.py`

## Python Identifiers
- Name used for variable, function, class, module, etc.
- Rules: starts with **letter (A-Z, a-z)** or **underscore (_)**, followed by letters/digits/underscores
- **No** special characters like `@`, `$`, `%` allowed
- **Case-sensitive** (`Manpower` ≠ `manpower`)

**Naming Conventions:**
- Class names → start with **uppercase**
- Other identifiers → start with **lowercase**
- `_single_leading_underscore` → private identifier
- `__double_leading_underscore` → strongly private identifier
- `__double_leading_and_trailing__` → language-defined special name (dunder/magic method)

## Reserved Words (Keywords)
- All Python keywords are **lowercase only**
- Cannot be used as variable/constant/identifier names
- Examples: `and`, `as`, `break`, `class`, `def`, `else`, `for`, `if`, `import`, `while`, `True`, `False`, `None`, etc.

## Lines & Indentation
- Python uses **indentation** (not braces `{}`) to define code blocks
- All statements in a block **must have the same indentation**
- Inconsistent indentation → **error**

## Multi-Line Statements
- Line continuation character: **`\`**
```python
total = item_one + \
        item_two + \
        item_three
```
- Statements inside `[]`, `{}`, `()` don't need `\` to continue across lines

## Quotations
- Python accepts **single (`'`)**, **double (`"`)**, and **triple (`'''` / `"""`)** quotes
- Same quote type must start and end the string
- **Triple quotes** → used for multi-line strings

## Comments
- Single-line: starts with **`#`** (everything after it on that line is ignored)
- Multi-line/block comment trick: use **triple-quoted string** (not assigned to a variable)
- Comments are ignored by the interpreter; used to improve readability

## Blank Lines
- Lines with only whitespace are **ignored** by Python
- In interactive mode, an empty line is needed to **terminate a multiline statement**

## Multiple Statements on One Line
- Use **semicolon (`;`)** to separate statements
```python
import sys; x = 'foo'; sys.stdout.write(x + '\n')
```

## Suites
- A group of statements forming one code block = **suite**
- Compound statements (`if`, `while`, `def`, `class`) need:
  - A **header line** ending with **colon (`:`)**
  - Followed by an **indented suite**

## Command Line Arguments
- Run `python3 -h` to see usage options and help
- Scripts can be programmed to accept custom command-line options (advanced topic)

## Key Takeaway
Python syntax emphasizes **readability** — indentation replaces braces, semicolons are optional, and comments/blank lines are ignored by the interpreter.


# Python Variables — Quick Revision

- **Variable** = symbolic name referring to an object in memory (not the memory location itself, unlike C/C++)
- No explicit declaration needed — created automatically on assignment (`=`)

### id()
```python
id(x)   # returns memory address of object
```

### Creating & Printing
```python
counter = 100
miles = 1000.0
name = "Zara"
print(counter)
```

### del
```python
del counter        # deletes variable
del a, b            # multiple deletion
```

### type()
```python
type(x)   # returns data type, e.g. <class 'int'>
```

### Casting
```python
x = str(10)
y = int(10)
z = float(10)
```

### Case-Sensitivity
`age` and `Age` are different variables.

### Multiple Assignment
```python
a = b = c = 10        # same value
a, b, c = 10, 20, 30   # different values
```

### Naming Rules
- Start with letter/underscore, no digits/special chars at start
- Case-sensitive, no reserved keywords
- Styles: `camelCase`, `PascalCase`, `snake_case`

### Local Variable (inside function)
```python
def sum(x, y):
    total = x + y
    return total
```

### Global Variable (outside function)
```python
x, y = 5, 10
def sum():
    return x + y
```

### Constants
No true constants — convention: `PI_VALUE` (all-caps = "screaming snake case")

## Python vs C/C++ — Variable Concept

### C/C++
- A variable is a **fixed memory address** (a box with a name)
- `a = 10` → value `10` is stored **inside** that box
- If you do `a = 50` later, the **same box** is overwritten with `50`

### Python
- A variable is just a **label/tag** pointing to an object somewhere in memory
- `a = 10` → creates an object `10` in memory, and label `a` points to it
- If you do `a = 50` later, Python does **not** overwrite `10`. Instead:
  - A **new object `50`** is created at a different memory location
  - Label `a` is moved to point to this new object `50`
  - The old object `10` is left with **no label pointing to it**
  - Python's **garbage collector** automatically frees that unreferenced `10` from memory

### Simple Analogy
- C/C++ variable = a **box** you keep replacing the contents of
- Python variable = a **sticky note** you can move from one object to another


# Python Private Variables — Quick Revision

- **Encapsulation** → achieved using private variables/methods
- Python has **no strict access modifiers**; uses **naming conventions**:
  - `var` → Public
  - `_var` → Protected (accessible in class + subclasses)
  - `__var` → Private (accessible only within defining class)

## Defining Private Variable
```python
class MyClass:
    def __init__(self):
        self.__private_var = "I am Private"

    def show_private(self):
        return self.__private_var

obj = MyClass()
print(obj.show_private())    # ✓ Access via method
# print(obj.__private_var)   # ✗ AttributeError
```

## Name Mangling
- `__var` internally renamed to `_ClassName__var`
- Not truly private — still accessible via mangled name (not recommended)
```python
print(obj._MyClass__private_var)   # ✓ Works
```

## Private Methods
- Defined with `__` prefix, same mangling rule applies
```python
class MyClass:
    def __private_method(self):
        return "private method"

obj._MyClass__private_method()   # ✓ via mangling
```

## Real-World Example (Bank Account)
```python
class BankAccount:
    def __init__(self, acc_no, balance):
        self.__account_number = acc_no
        self.__balance = balance

    def deposit(self, amount):
        self.__balance += amount
        return self.__balance

    def get_balance(self):
        return self.__balance
```
- Direct access (`account.__balance`) → **fails**
- Access only via **getter/setter methods** (`get_balance()`, `deposit()`)

## Public vs Protected vs Private

| Feature | Public | Protected | Private |
|---|---|---|---|
| Syntax | `var` | `_var` | `__var` |
| Access | Anywhere | Class + subclasses | Only within class |
| Security | Least | Moderate | Most |

## Key Takeaway
`__` = private (name-mangled) → access via getter/setter methods, not directly.

# Python Data Types — Quick Revision

- Data types in Python are actually **classes**; variables are their **instances**
- Since Python is **dynamically typed**, type is determined **at runtime**

## Categories of Data Types
| Category | Types |
|---|---|
| Numeric | `int`, `float`, `complex` |
| String | `str` |
| Sequence | `list`, `tuple`, `range` |
| Binary | `bytes`, `bytearray`, `memoryview` |
| Dictionary | `dict` |
| Set | `set`, `frozenset` |
| Boolean | `bool` |
| None | `NoneType` |

## 1. Numeric Data Types
- **int** → signed integers
- **float** → floating point values
- **complex** → `x+yj` form (real + imaginary, suffixed with `j`)

```python
a = 100          # int
c = 20.345       # float
d = 10 + 3j      # complex

print(type(a))   # <class 'int'>
print(type(c))   # <class 'float'>
print(type(d))   # <class 'complex'>
```

## 2. String Data Type
- Sequence of Unicode characters; **immutable**
- Single `'`, double `"`, triple `'''`/`"""` quotes → all equivalent
- Belongs to class `str`
- Supports **slicing** and **concatenation**, not arithmetic

```python
str1 = 'Hello World!'

print(str1)          # Hello World!
print(str1[0])       # H  (indexing)
print(str1[2:5])     # llo  (slicing)
print(str1[2:])      # llo World!
print(str1 * 2)      # repetition
print(str1 + "TEST") # concatenation
```

## Key Takeaway
- `+` → concatenation, `*` → repetition (for strings)
- Indexing starts at `0`; negative indexing starts at `-1` (from end)

# Python Sequence Data Types — Quick Revision

- **Sequence** = ordered collection of items
- Items have a **positional index** starting at `0`
- Conceptually similar to **arrays in C/C++**
- Sequences are **bounded** and **iterable**

## Types of Sequences
- **List**
- **Tuple**
- **Range**

## (a) Python List Data Type

- Most versatile compound data type
- Items separated by commas, enclosed in **square brackets `[]`**
- Unlike C arrays, a list can hold items of **different data types**
- Belongs to class `list`

```python
type([2023, "Python", 3.11, 5+6j])   # <class 'list'>
```

### Nested List
- A list can contain another list as an item

```python
[['One', 'Two'], [1, 2, 3], [1.0, 2.0]]
```

- Can also contain: numbers, strings, tuple, dictionary, set, or objects

### Accessing List Elements
- Uses **slice operator** `[ ]` and `[:]`, indexing starts at `0` (from front), `-1` (from end)
- `+` → concatenation operator
- `*` → repetition operator

```python
list = ['abcd', 786, 2.23, 'john', 70.2]
tinylist = [123, 'john']

print(list)            # ['abcd', 786, 2.23, 'john', 70.2]
print(list[0])         # abcd
print(list[1:3])       # [786, 2.23]
print(list[2:])        # [2.23, 'john', 70.2]
print(tinylist * 2)    # [123, 'john', 123, 'john']
print(list + tinylist) # ['abcd', 786, 2.23, 'john', 70.2, 123, 'john']
```

## Key Takeaway
- List = mutable, ordered, allows mixed data types
- `+` → concatenation, `*` → repetition, `[:]` → slicing

# Python Tuple — Quick Revision

- Sequence type like list, but enclosed in **parentheses `()`**
- Belongs to class `tuple`; indexing starts at `0`
- Parentheses are **optional** — comma-separated values default to tuple

```python
t = (2023, "Python", 3.11)
type(t)          # <class 'tuple'>

x = 1, 2, 3      # also a tuple, no parentheses needed
```

## Example
```python
tuple = ('abcd', 786, 2.23, 'john', 70.2)
tinytuple = (123, 'john')

print(tuple[0])           # abcd
print(tuple[1:3])         # (786, 2.23)
print(tinytuple * 2)      # (123, 'john', 123, 'john')
print(tuple + tinytuple)  # concatenation
```

## List vs Tuple
| List `[]` | Tuple `()` |
|---|---|
| Mutable | **Immutable** |
| `list[2] = 1000` ✓ valid | `tuple[2] = 1000` ✗ invalid |

**Key takeaway:** Tuple = read-only list.

# Python Type Casting — Revision Notes

## What is Type Casting?
Converting an object of one data type into another. Python supports two kinds:
- **Implicit casting** — done automatically by Python
- **Explicit casting** — done manually using built-in functions

---

## 1. Implicit Casting
- Python is **strongly typed** → no automatic conversion between unrelated types (e.g., string → number never happens automatically).
- Automatic conversion only happens **int → float** during arithmetic (to avoid data loss).
- `bool` → upgraded to `int` → then `float` if needed.

```python
a = 10      # int
b = 10.5    # float
c = a + b   # a is upgraded to 10.0 internally
print(c)    # 20.5

# Boolean example (True = 1, False = 0)
a = True
b = 10.5
c = a + b
print(c)    # 11.5
```

**Key point:** int→float is safe (no data loss), so it's automatic. float→int is NOT automatic (would lose the fractional part).

---

## 2. Explicit Casting
Done manually using `int()`, `float()`, `str()`, `list()`, `tuple()`, etc.

### `int()` Function
Converts float, string, or bool → int.

```python
int(10.5)          # 10  (truncates decimal)
int(2*3.14)         # 6
int(True)           # 1
int("100")          # 100
int("10.5")          # ValueError! (string must be a valid int literal)
```

**Base conversion (binary/octal/hex string → int):**
```python
int("110011", 2)    # 51   (binary)
int("20", 8)         # 16   (octal)
int("2A9", 16)        # 681  (hexadecimal)
```

### `float()` Function
Converts int or string → float.

```python
float(100)           # 100.0
float("9.99")          # 9.99
float("1,234.50")        # ValueError! (comma not allowed)
float("1.00E4")        # 10000.0  (scientific notation works)
```

### `str()` Function
Converts any object → string (wraps value in quotes).

```python
str(10)              # '10'
str(11.10)             # '11.1'
str(10E4)             # '100000.0'
str([1,2,3])           # '[1, 2, 3]'
str((1,2,3))            # '(1, 2, 3)'
str({1:100, 2:200})       # '{1: 100, 2: 200}'
```

---

## 3. Sequence Type Conversion
`list()`, `tuple()`, `str()` can convert between List, Tuple, and String.

```python
a = [1,2,3,4,5]   # List
b = (1,2,3,4,5)   # Tuple
c = "Hello"       # String

list(c)   # ['H','e','l','l','o']  → splits string into chars
list(b)   # [1,2,3,4,5]            → tuple → list
tuple(c)  # ('H','e','l','l','o')  → splits string into chars
tuple(a)  # (1,2,3,4,5)            → list → tuple
str(a)    # '[1, 2, 3, 4, 5]'      → wraps in quotes
```

---

## Quick Revision Table

| Function | Converts From              | Notes                                  |
|----------|-----------------------------|------------------------------------------|
| `int()`  | float, str, bool             | float truncates; str must be valid int    |
| `float()`| int, str                     | str must be valid float / scientific format |
| `str()`  | any object                    | wraps result in quotes                    |
| `list()` | str, tuple                    | splits string into chars                  |
| `tuple()`| str, list                     | splits string into chars                  |

## Common Errors to Remember
- `int("10.5")` → **ValueError** (not a valid int literal)
- `float("1,234.50")` → **ValueError** (comma not allowed)
- float → int is **never implicit** (data loss risk)

# Python Unicode System — Revision Notes

## What is Unicode?
- Unicode is a standard that lets software display text in many languages (English, French, Japanese, Hebrew, Hindi, etc.).
- A **character** is the smallest unit of text (e.g., 'A', 'B', '¾').
- A **Unicode string** = sequence of **code points** (numbers from `0` to `0x10FFFF`, i.e., 0–1,114,111 decimal).
- Code points are stored in memory as **code units**, which are then mapped to **8-bit bytes**.

---

## Character Encoding
- **Encoding** = rules for converting a Unicode string into a sequence of bytes.
- Three main encoding types:
  - **UTF-8**
  - **UTF-16**
  - **UTF-32**
  (UTF = Unicode Transformation Format)

---

## Python's Unicode Support
- Python 3.x has **built-in Unicode support**.
- The `str` type stores Unicode characters — any string (single/double/triple-quoted) is Unicode by default.
- Default source code encoding = **UTF-8**.
- A string can hold either the literal character or its Unicode escape value (`\uXXXX`).

```python
var = "3/4"
print(var)          # 3/4

var = "\u00BE"        # ¾ symbol via unicode value
print(var)           # ¾
```

```python
# Building "10" using unicode values of '1' and '0'
var = "\u0031\u0030"
print(var)           # 10
```

---

## Strings vs Bytes
| Concept | Meaning |
|---------|---------|
| **String (`str`)** | Human-readable text |
| **Bytes (`bytes`)** | Binary data representation of characters |
| **Encoding** | `str` → `bytes` (method of **string**: `.encode()`) |
| **Decoding** | `bytes` → `str` (method of **bytes object**: `.decode()`) |

⚠️ Don't confuse the two — `encode()` belongs to `str`, `decode()` belongs to `bytes`.

### Example: ASCII string → bytes → back to string
```python
string = "Hello"
tobytes = string.encode('utf-8')
print(tobytes)        # b'Hello'

string = tobytes.decode('utf-8')
print(string)         # Hello
```

### Example: Non-ASCII character (₹ Rupee symbol)
```python
string = "\u20B9"          # ₹
print(string)             # ₹

tobytes = string.encode('utf-8')
print(tobytes)            # b'\xe2\x82\xb9'

string = tobytes.decode('utf-8')
print(string)             # ₹
```

---

## Quick Revision Points
- Unicode code point range: `0` to `0x10FFFF`
- Python 3 `str` = Unicode by default
- Default source encoding = **UTF-8**
- `\uXXXX` → escape sequence for a Unicode code point
- `str.encode()` → converts string to bytes
- `bytes.decode()` → converts bytes back to string
- Non-ASCII characters (like ₹) take **multiple bytes** in UTF-8 (e.g., ₹ → `b'\xe2\x82\xb9'`, 3 bytes)

Python Literals — Revision Notes
Definition
A literal is a fixed value written directly in Python source code.
```python
x = 10
```
Here, `10` is a literal.
`x * 2` is not a literal because `20` is obtained through an expression.
Types of Python Literals
Integer Literal
Float Literal
Complex Literal
String Literal
List Literal
Tuple Literal
Dictionary Literal
---
1. Integer Literal
Integer literals represent whole numbers.
Decimal Literal
Uses digits 0–9.
```python
x = 10
y = -25
z = 0
```
Octal Literal
Uses digits 0–7 and prefix `0o` or `0O`.
```python
x = 0O34
```
`0O34` = 28 in decimal.
Hexadecimal Literal
Uses 0–9, a–f and prefix `0x` or `0X`.
```python
x = 0X1C
```
`0X1C` = 28 in decimal.
> **Important:** Octal and hexadecimal literals are internally treated as `int`.
---
2. Float Literal
A floating-point number contains an integral part + fractional part.
```python
x = 25.55
y = 0.05
z = -12.2345
```
Scientific Notation
Used for very large or very small numbers.
```text
number E/e exponent
```
Examples:
```python
1.23E5   # 123000.0
1.23E-2  # 0.0123
```
> **Remember:** Float literals have type `float`.
---
3. Complex Literal
A complex number contains a real part and an imaginary part.
The imaginary part is represented using `j` or `J`.
Format
```text
x + yj
```
Examples:
```python
x = 2 + 3j
y = 2.5 + 4.6j
```
Type: `complex`
> **Remember:** Python uses **`j`**, not `i`, for the imaginary component.
---
4. String Literal
A string is an immutable sequence of Unicode characters.
Strings can be written using:
Single Quotes
```python
'hello'
```
Double Quotes
```python
"hello"
```
Triple Quotes
```python
"""hello"""
```
All have type `str`.
Quotes Inside Strings
Use the opposite type of quotation mark:
```python
'Welcome to "Python Tutorial"'
```
or
```python
"Welcome to 'Python Tutorial'"
```
---
5. List Literal
A list is an ordered collection of objects.
Written using square brackets `[ ]`
Items are separated by commas
Can contain different data types
Index starts from 0
Example:
```python
L1 = [1, "Ravi", 75.50, True]
```
Type: `list`
---
6. Tuple Literal
A tuple is an ordered collection of objects.
Written using parentheses `( )`
Items are separated by commas
Index starts from 0
Can contain different data types
Example:
```python
T1 = (1, "Ravi", 75.50, True)
```
Tuple Without Parentheses
Parentheses are optional in a comma-separated sequence:
```python
T1 = 1, "Ravi", 75.50, True
```
This is still a tuple.
> **Key point:** The comma is what makes it a tuple.
---
7. Dictionary Literal
A dictionary is a collection of key-value pairs.
Syntax
```python
{key: value}
```
Example:
```python
capitals = {
    "USA": "New York",
    "France": "Paris",
    "India": "New Delhi"
}
```
Important Rules
Uses curly brackets `{ }`
Key and value are separated by `:`
Multiple pairs are separated by commas
Keys must be immutable
Number, string, and tuple can be keys
A key cannot appear more than once
If a key appears multiple times, the last value is retained
Values can be of any data type
---
⚡ 30-Second Revision
Literal	Syntax / Example	Type
Integer	`10`, `0O34`, `0X1C`	`int`
Float	`25.55`, `1.23E5`	`float`
Complex	`2+3j`	`complex`
String	`"Hello"`	`str`
List	`[1, 2, 3]`	`list`
Tuple	`(1, 2, 3)`	`tuple`
Dictionary	`{"a": 1}`	`dict`
⭐ Most Important Exam Points
`0O` → Octal
`0X` → Hexadecimal
`j` → Complex
`[ ]` → List
`( )` → Tuple
`{key:value}` → Dictionary
`E/e` → Scientific notation
String → Immutable Unicode sequence


# Python Operators — Revision Notes

## 1. What are Operators?
Operators are special symbols used to perform operations on **operands** (variables, values, or expressions).

- **Unary operators** — need only **one** operand.
- **Binary operators** — need **two** operands.
- **Operand** — the variable/value/expression the operator acts on.

## 2. Categories of Python Operators
1. Arithmetic Operators
2. Comparison (Relational) Operators
3. Assignment Operators
4. Logical Operators
5. Bitwise Operators
6. Membership Operators
7. Identity Operators

---

## 3. Arithmetic Operators
Used for basic math. (Assume `a = 10, b = 20`)

| Operator | Name | Example |
|---|---|---|
| `+` | Addition | `a + b = 30` |
| `-` | Subtraction | `a - b = -10` |
| `*` | Multiplication | `a * b = 200` |
| `/` | Division | `b / a = 2` |
| `%` | Modulus | `b % a = 0` |
| `**` | Exponent | `a**b = 10**20` |
| `//` | Floor Division | `9 // 2 = 4` |

**Key point:** `/` always gives a float; `//` gives the floor (integer-like) result.

---

## 4. Comparison (Relational) Operators
Compare two values and return `True`/`False`. (Assume `a = 10, b = 20`)

| Operator | Name | Example |
|---|---|---|
| `==` | Equal | `(a == b)` → False |
| `!=` | Not equal | `(a != b)` → True |
| `>` | Greater than | `(a > b)` → False |
| `<` | Less than | `(a < b)` → True |
| `>=` | Greater or equal | `(a >= b)` → False |
| `<=` | Less or equal | `(a <= b)` → True |

---

## 5. Assignment Operators
Used to assign (and update) values in variables.

| Operator | Example | Same As |
|---|---|---|
| `=` | `a = 10` | `a = 10` |
| `+=` | `a += 30` | `a = a + 30` |
| `-=` | `a -= 15` | `a = a - 15` |
| `*=` | `a *= 10` | `a = a * 10` |
| `/=` | `a /= 5` | `a = a / 5` |
| `%=` | `a %= 5` | `a = a % 5` |
| `**=` | `a **= 4` | `a = a ** 4` |
| `//=` | `a //= 5` | `a = a // 5` |
| `&=` | `a &= 5` | `a = a & 5` |
| `\|=` | `a \|= 5` | `a = a \| 5` |
| `^=` | `a ^= 5` | `a = a ^ 5` |
| `>>=` | `a >>= 5` | `a = a >> 5` |
| `<<=` | `a <<= 5` | `a = a << 5` |

---

## 6. Bitwise Operators
Work directly on **bits** (binary representation of numbers).

| Operator | Name | Example |
|---|---|---|
| `&` | AND | `a & b` |
| `\|` | OR | `a \| b` |
| `^` | XOR | `a ^ b` |
| `~` | NOT (complement) | `~a` |
| `<<` | Left shift (zero fill) | `a << 3` |
| `>>` | Right shift (signed) | `a >> 3` |

**Note:** `~a` gives `-(a+1)` because of two's complement representation.

---

## 7. Logical Operators
Combine multiple conditions. (`a = 10, b = 20`)

| Operator | Name | Example |
|---|---|---|
| `and` | AND | `a and b` |
| `or` | OR | `a or b` |
| `not` | NOT | `not(a)` |

---

## 8. Membership Operators
Check if a value exists inside a sequence (string, list, tuple, etc.)

| Operator | Description | Example |
|---|---|---|
| `in` | True if value found in sequence | `a in b` |
| `not in` | True if value NOT found in sequence | `a not in b` |

---

## 9. Identity Operators
Compare **memory locations** (object identity), not values.

| Operator | Description | Example |
|---|---|---|
| `is` | True if both refer to the same object | `a is b` |
| `is not` | True if both do NOT refer to the same object | `a is not b` |

**Key distinction:** `==` checks value equality; `is` checks object identity (same memory reference).

---

## 10. Operator Precedence (Highest → Lowest)

| Rank | Operator(s) | Description |
|---|---|---|
| 1 | `**` | Exponentiation |
| 2 | `~  +  -` | Complement, unary plus/minus |
| 3 | `*  /  %  //` | Multiply, divide, modulo, floor division |
| 4 | `+  -` | Addition, subtraction |
| 5 | `>>  <<` | Bitwise right/left shift |
| 6 | `&` | Bitwise AND |
| 7 | `^  \|` | Bitwise XOR, OR |
| 8 | `<=  <  >  >=` | Comparison operators |
| 9 | `<>  ==  !=` | Equality operators |
| 10 | `=  %=  /=  //=  -=  +=  *=  **=` | Assignment operators |
| 11 | `is  is not` | Identity operators |
| 12 | `in  not in` | Membership operators |
| 13 | `not  or  and` | Logical operators |

> **Mnemonic tip:** Arithmetic → Shift/Bitwise → Comparison → Assignment → Identity → Membership → Logical (highest to lowest, broadly).

---

## Quick Revision Checklist
- [ ] Difference between `/` and `//`
- [ ] `==` vs `is`
- [ ] Bitwise operators require binary understanding — practice `bin()` conversions
- [ ] Assignment operators are shorthand for "operate-and-store"
- [ ] Precedence order — exponent highest, logical (`not/or/and`) lowest

# Python Arithmetic Operators — Revision Notes

## 1. Overview
- Arithmetic operators perform math operations: addition, subtraction, multiplication, division, etc.
- They are **binary operators** — always operate on **two operands**.
- Python supports **mixed arithmetic**: the two operands can be of different number types (int, float, complex).

## 2. List of Arithmetic Operators
(Assume `a = 10, b = 20`)

| Operator | Name | Example |
|---|---|---|
| `+` | Addition | `a + b = 30` |
| `-` | Subtraction | `a - b = -10` |
| `*` | Multiplication | `a * b = 200` |
| `/` | Division | `b / a = 2` |
| `%` | Modulus | `b % a = 0` |
| `**` | Exponent | `a**b = 10**20` |
| `//` | Floor Division | `9 // 2 = 4` |

---

## 3. Addition (`+`)
- Adds two numeric operands.
- **int + int → int**
- **int + float → float**
- **complex + float → complex** (float adds only to the real part)

```
a = 10+5j; b = 20.5
a + b = (30.5+5j)
```

---

## 4. Subtraction (`-`)
- Subtracts the second operand from the first.
- Result is negative if the second operand is larger.
- **complex - float** → only the real part changes; imaginary part stays as in the complex operand (sign flips depending on order).

```
a = 10+5j; b = 20.5
a - b = (-10.5+5j)
b - a = (10.5-5j)
```

---

## 5. Multiplication (`*`)
- Returns product of two operands.
- Sign rules: (−)×(−) = +, (+)×(−) = −.
- Order of operands does not change result (commutative).
- **complex × float** → both real and imaginary parts of the complex number get multiplied by the float.

```
a = 10+5j; b = 20.5
a * b = (205+102.5j)
```

---

## 6. Division (`/`)
- Symbol: `/` (forward slash).
- **Numerator ÷ Denominator.**
- Result is **always a float**, even for two integers.
- Raises **`ZeroDivisionError`** if denominator is 0.
- **complex / float** → both real & imaginary parts divided by the float.
- If numerator = 0 (and denominator ≠ 0) → result is always `0.0`.

```
a = 7.5+7.5j; b = 2.5
a / b = (3+3j)
```

**Error example:**
```
a = 0; b = 2.5
b / a  →  ZeroDivisionError: float division by zero
```

---

## 7. Modulus (`%`)
- Also called **Remainder operator**.
- Returns the remainder after integer division of numerator by denominator.
- `10 % 3 = 1` (quotient 3, remainder 1)
- If numerator is completely divisible → remainder is `0`.
- If numerator < denominator → remainder = numerator.
- If either operand is a **float**, result is always a **float**.
- Raises `ZeroDivisionError` if denominator is 0.
- **Not supported for complex numbers** → raises `TypeError`.

```
a = 10; b = 4
a % b = 2
b % a = 4
```

---

## 8. Exponent (`**`)
- Symbol: `**` (double asterisk) — "a raised to power b".
- **int ** int → int**
- **float involved → float**
- **complex involved → complex**
- Base `0` → result is `0`.
- Exponent `0` → result is always `1` (as float if base is float: `1.0`).

```
a = 1+2j; b = 4
a ** b = (-7-24j)
```

---

## 9. Floor Division (`//`)
- Also called **integer division**. Symbol: `//`.
- Returns the **quotient with the fractional part removed** — NOT the same as truncation when negatives are involved.
- If both operands positive → strips decimal part (rounds toward zero effectively since both positive).
  - `9.8 // 2` → pure division = 4.9 → floor = **4**
- If one operand is negative → result is **rounded away from zero / toward negative infinity**.
  - `-9.8 // 2` → pure division = -4.9 → floor = **-5**

```
a = 9;  b = -2   → a // b = -5
a = 10; b = 1.5  → a // b = 6.0
a = -10; b = 1.5 → a // b = -7.0
```

---

## 10. Precedence & Associativity (Arithmetic Group)

| Operator(s) | Description | Associativity | Example |
|---|---|---|---|
| `**` | Exponent | **Right to Left** | a ** (b ** c) |
| `%  *  /  //` | Modulus, Multiplication, Division, Floor Division | **Left to Right** | (a / b)/c |
| `+  -` | Addition, Subtraction | **Left to Right** | (a + b) + c |

> **Key exception:** Exponent (`**`) is the ONLY arithmetic operator with right-to-left associativity. All others go left to right.

---

## 11. Arithmetic with Complex Numbers — Summary

| Operation | Rule |
|---|---|
| Addition/Subtraction | Add/subtract real parts together and imaginary parts together |
| Multiplication | Uses binomial expansion: `(a+bj)*(x+yj) = (ax−by) + (ay+xb)j` |
| Division | Multiply numerator & denominator by the **conjugate** of the denominator, then simplify |
| Modulus (`%`) | **Not supported** — raises `TypeError` |
| Floor Division (`//`) | **Not supported** for complex numbers |

**Conjugate:** flips the sign of the imaginary part.
```python
a = 5 + 6j
a.conjugate()   # → (5-6j)
```

**Multiplication example:**
```
a = 6+4j; b = 3+2j
a*b = (18-8) + (12+12)j = 10+24j
```

**Division example (using conjugate):**
```
a = 6+4j; b = 3+2j
a/b = (6+4j)(3-2j) / (3+2j)(3-2j) = 26/13 = (2+0j)
```

---

## Quick Revision Checklist
- [ ] `/` always returns float; `//` returns floor value
- [ ] Modulus & floor division are **undefined for complex numbers**
- [ ] Exponent (`**`) has **right-to-left** associativity — the exception among arithmetic ops
- [ ] Floor division with negative operand rounds **away from zero**, not just truncates
- [ ] Complex number math: add/subtract component-wise; multiply via binomial expansion; divide using the conjugate
- [ ] `ZeroDivisionError` is raised for `/` and `%` with denominator 0 (not for `**`)

# Python Comparison Operators — Revision Notes

## 1. Overview
- Comparison operators (a.k.a. **relational operators**) are heavily used in conditional statements (`if`, `elif`, `else`) and loops (`while`, `for`).
- They are **binary operators** (need two operands).
- An expression using a comparison operator is a **Boolean expression** — always evaluates to `True` or `False`.

## 2. The Six Comparison Operators

| Operator | Meaning | Example |
|---|---|---|
| `<` | Less than | `a < b` |
| `>` | Greater than | `a > b` |
| `<=` | Less than or equal to | `a <= b` |
| `>=` | Greater than or equal to | `a >= b` |
| `==` | Is equal to | `a == b` |
| `!=` | Is not equal to | `a != b` |

- Operands can be Python **literals, variables, or expressions**.
- Since Python supports **mixed arithmetic**, operands of different number types can be compared.

---

## 3. Comparison of Integers
```python
a = 5; b = 7
a > b   # False
a < b   # True
```

## 4. Comparison of Int vs Float
- Value comparison, not type comparison — `10 == 10.0` → `True`.
```python
a = 10; b = 10.0
a == b   # True
a != b   # False
```

## 5. Comparison of Complex Numbers
- Complex numbers **do NOT support `<` and `>`**.
- They **DO support `==` and `!=`**.

```python
a = 10+1j; b = 10-1j
a == b   # False
a != b   # True
a < b    # TypeError: '<' not supported between instances of 'complex' and 'complex'
```

**Key rule:** Using `<` or `>` on complex numbers → raises `TypeError`.

---

## 6. Comparison of Booleans
- In Python, `True == 1` and `False == 0` internally.
- Any non-zero number is treated as `True`.
- Booleans CAN be compared with `<`, `>`, `==`, `!=`.

```python
a = True; b = False
a < b   # False   (1 < 0 → False)
a > b   # True    (1 > 0 → True)
```
> Interesting fact from the text: `False < True` evaluates to `True`.

---

## 7. Comparison of Sequence Types

### General Rule
- Only **similar sequence types** can be compared.
- A `tuple` **cannot** be compared with a `list`, even with identical elements → raises `TypeError`.

```python
a = (1,2,3); b = [1,2,3]
a < b   # TypeError: '<' not supported between instances of 'tuple' and 'list'
```

### Lexicographical Ordering (how sequences are compared)
1. Compare item at index 0 of both sequences.
2. If equal, move to index 1, then 2, etc.
3. Stop at the first index where items differ — the comparison result depends on those two items.
4. If one sequence is a prefix (initial sub-sequence) of the other, the **shorter sequence is considered smaller**.
5. If **all** items are equal and lengths match, the sequences are equal.

**String example (Unicode order):**
```python
a = 'BAT'; b = 'BALL'
a < b   # False
a > b   # True   ('T' comes after 'L' in Unicode)
```

**Tuple example:**
```python
a = (1,2,4); b = (1,2,3)
a < b   # False
a > b   # True   (differ at index 2: 4 > 3)
```

---

## 8. Comparison of Dictionary Objects
- `<` and `>` are **NOT defined** for dictionaries → raises `TypeError: '<' not supported between instances of 'dict' and 'dict'`.
- `==` / `!=` work — as per the source material, equality is checked by **comparing the number of key-value pairs (length)**; a dict with fewer elements is treated as "less than" one with more (per this text's explanation).

```python
a = {1:1, 2:2}
b = {2:2, 1:1, 3:3}
a == b   # False
a != b   # True
```

---

## Quick Revision Checklist
- [ ] There are **6** comparison operators: `<  >  <=  >=  ==  !=`
- [ ] Complex numbers: only `==` / `!=` work; `<` / `>` → `TypeError`
- [ ] Booleans behave as integers (`True=1`, `False=0`) and support all 6 operators
- [ ] Different sequence types (e.g., tuple vs list) **cannot** be compared → `TypeError`
- [ ] Same-type sequences are compared **lexicographically**, index by index
- [ ] Shorter sequence that's a prefix of the longer one is considered smaller example a=[1,2],b=[1,2,3] b>a #True
- [ ] Dictionaries: `<` / `>` not supported; equality is checked via `==` / `!=`

# Python Assignment Operators — Revision Notes

## Assignment Operator (`=`)
- Assigns the value of the right-hand expression to the variable on the left.
- Not the same as mathematical equality — `a = a + b` is valid because `=` means "assign," not "is equal to."
- Example: `a = 10; b = 5; a = a + b` → `a` becomes `15`.

## Augmented (Compound) Assignment Operators
- Combine an arithmetic/comparison operation with assignment in one statement.
- General form: `a OP= b` is equivalent to `a = a OP b`.
- Python supports mixed-type operands; if the right operand's type is "wider," the left operand's type changes to match after the operation.

| Operator | Name | Equivalent To |
|---|---|---|
| `+=` | Augmented Addition | `a = a + b` |
| `-=` | Augmented Subtraction | `a = a - b` |
| `*=` | Augmented Multiplication | `a = a * b` |
| `/=` | Augmented Division | `a = a / b` |
| `%=` | Augmented Modulus | `a = a % b` |
| `**=` | Augmented Exponent | `a = a ** b` |
| `//=` | Augmented Floor Division | `a = a // b` |

## Behavior by Operator

**`+=` (Addition)**
- `int += int` → `int`
- `int += float` → `float`
- `float += complex` → `complex`

**`-=` (Subtraction)**
- Same type-widening rules as `+=`.
- `int -= int` → `int`; `int -= float` → `float`; `float -= complex` → `complex`.

**`*=` (Multiplication)**
- `int *= int` → `int`; `int *= float` → `float`.
- `complex *= complex` → follows standard complex-number multiplication rules.

**`/=` (Division)**
- Division of `int` or `float` operands always returns a `float`.
- Division of two `complex` numbers returns a `complex` result.

**`%=` (Modulus)**
- Works for `int` and `float` operands.
- **Not supported** for `complex` numbers.

**`**=` (Exponent)**
- Raises `a` to the power `b` and reassigns to `a`.
- Works across `int`, `float`, and `complex` types.

**`//=` (Floor Division)**
- Performs floor division and assigns the result.
- **Cannot be used with complex numbers.**

## Key Points to Remember
- `int op int` generally stays `int` (except `/=`, which always gives `float`).
- Mixing `int`/`float` → result is `float`.
- Mixing with `complex` → result is `complex`, except `%=` and `//=`, which don't support `complex` at all.
- `/=` always returns `float` (or `complex`, if operands are complex) — never `int`.

# Python Logical Operators — Revision Notes

## Overview
- Used to form compound Boolean expressions from operands that are themselves Boolean expressions.
  - e.g. `age > 16 and marks > 80`, `percentage < 50 or attendance < 75`
- Three logical operators: `and`, `or`, `not` — always lowercase.

## Falsy vs Truthy Values
Python treats the following as **False**:
- The keyword `False`
- `None`
- Numeric zero (`0`, `0.0`, `0j`, etc.)
- Empty sequences: strings `""`, tuples `()`, lists `[]`
- Empty dictionaries `{}` and empty sets `set()`

All other values are treated as **True**.

## Truth Tables

**`and`** — True only if both operands are True

| a | b | a and b |
|---|---|---|
| F | F | F |
| F | T | F |
| T | F | F |
| T | T | T |

**`or`** — False only if both operands are False

| a | b | a or b |
|---|---|---|
| F | F | F |
| F | T | T |
| T | F | T |
| T | T | T |

**`not`** — unary, reverses the operand

| a | not(a) |
|---|---|
| F | T |
| T | F |

## Evaluation Rules (Short-Circuiting)
- **`x and y`**: evaluates `x` first. If `x` is falsy, returns `x` without evaluating `y`. Otherwise evaluates and returns `y`.
- **`x or y`**: evaluates `x` first. If `x` is truthy, returns `x` without evaluating `y`. Otherwise evaluates and returns `y`.
- Because of this, `and`/`or` don't always return `True`/`False` — they return whichever **operand's value** decided the result.

## Behavior With Non-Boolean Operands
Logical operators work on any type — numbers, strings, tuples, lists — using their truthy/falsy status, but the operators return the actual **operand value**, not a plain boolean.

| Example | Result | Why |
|---|---|---|
| `10 and 20` | `20` | first operand truthy → evaluates & returns second |
| `10 or 20` | `10` | first operand truthy → short-circuits, returns first |
| `0 or 10` | `10` | first operand falsy → returns second |
| `20 or 0` | `20` | first operand truthy → returns first |
| `"Hello" and ()` | `()` | first truthy → returns second (empty tuple) |
| `() or "Hello"` | `"Hello"` | first falsy → returns second |
| `[1,2,3] and [10,20,30]` | `[10,20,30]` | first (non-empty) truthy → returns second |
| `[1,2,3] or [10,20,30]` | `[1,2,3]` | first (non-empty) truthy → short-circuits, returns first |

## Key Points to Remember
- `and`/`or` return one of the **operand values**, not necessarily `True`/`False`.
- Any non-zero number and any non-empty sequence/collection is truthy.
- Short-circuit evaluation means the second operand may not be evaluated at all — useful for avoiding errors (e.g. `x != 0 and 10/x > 1`).

# Python Bitwise Operators — Revision Notes

## Overview
- Operate on integers at the **bit level** — each operand is treated as a string of bits, not as a whole number.
- Six bitwise operators: `&`, `|`, `^`, `~`, `<<`, `>>`.
- All are binary (two operands) **except `~`**, which is unary.
- Worked example throughout uses `a = 60` (`0011 1100`) and `b = 13` (`0000 1101`) in 8-bit form.

## Bit-by-Bit Truth Tables

| a | b | a & b (AND) | a \| b (OR) | a ^ b (XOR) |
|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 0 |
| 0 | 1 | 0 | 1 | 1 |
| 1 | 0 | 0 | 1 | 1 |
| 1 | 1 | 1 | 1 | 0 |

- **AND (`&`)**: 1 only if *both* bits are 1.
- **OR (`|`)**: 1 if *at least one* bit is 1.
- **XOR (`^`)**: 1 only if the bits are *different* (exclusive or).

## Worked Examples (a=60, b=13)

| Operator | Expression | Bit operation | Result |
|---|---|---|---|
| AND | `a & b` | `00111100 & 00001101` | `12` (`00001100`) |
| OR | `a \| b` | `00111100 \| 00001101` | `61` (`00111101`) |
| XOR | `a ^ b` | `00111100 ^ 00001101` | `49` (`00110001`) |

- Binary equivalents can be checked with `bin(x)`, and converted back with `int('<binary_string>', 2)`.

## Bitwise NOT (`~`)
- Unary operator; flips every bit (1→0, 0→1) — the complement of the number.
- Python uses **2's complement**:
  - Positive `x` → complement is simply bits reversed.
  - Negative result `-x` is represented as `complement(x - 1)`.
  - e.g. `-1` = `complement(0)` = `11111111`; `-10` = `complement(9)` = `11110110` (8-bit).
- Example: `~60` → `-61`.

## Left Shift (`<<`)
- Shifts bits left by the given number of positions (equivalent to multiplying by `2^n`).
- `a << 2` on `60` (`00111100`) → `11110000` → **240**.

## Right Shift (`>>`)
- Shifts bits right by the given number of positions (equivalent to integer-dividing by `2^n`).
- `a >> 2` on `60` (`00111100`) → `00001111` → **15**.

## Key Points to Remember
- `&`, `|`, `^` compare operands bit-by-bit; results follow their respective truth tables.
- `~x` is equivalent to `-(x + 1)` (2's complement behavior).
- `<<` and `>>` shift bits and correspond to multiplication/division by powers of 2.
- Use `bin()` to inspect an integer's binary form and `int(binary_str, 2)` to convert back.

# Python Membership Operators — Short Notes

## Overview
- Check whether an item is present (member) inside a container: string, list, tuple, set, or dict.
- Two operators: `in` and `not in` — both return a Boolean, and are opposites of each other.

## `in` vs `not in`
- `x in container` → `True` if `x` is found inside `container`.
- `x not in container` → `True` if `x` is **not** found inside `container`.
- Case-sensitive for strings (Unicode-based) — `"To"` ≠ `"to"`.

```python
var = "TutorialsPoint"
"P" in var        # True
"tor" in var       # True
"To" in var        # False (case-sensitive)
"To" not in var    # True
```

## With Lists / Tuples
- Checks if a single value exists as an element.
- Numeric type doesn't matter for equality: `10.0`, `10`, `0x14`(=20) all match their int equivalents in the list.
```python
[10,20,30,40]
20 in var        # True
10.0 not in var  # False (10.0 == 10)
```
- Checking a **pair of successive values** as `(a, b)` returns `True` only if that exact sub-tuple exists as an element — not just present as consecutive items in the sequence.
```python
(10,20) in (10,20,30,40)        # False — no such element
(10,20) in ((10,20),30,40)      # True — (10,20) is itself an element
```

## With Sets
- Works the same way — checks if the value/tuple is an element of the set.
```python
20 in {10,20,30,40}          # True
(10,20) in {30,40,(10,20)}   # True
```

## With Dictionaries
- `in` / `not in` check only the **keys**, not the values.
```python
var = {1:10, 2:20, 3:30}
2 in var    # True  (2 is a key)
20 in var   # False (20 is a value, not a key)
```

## Key Points to Remember
- `in` and `not in` always give opposite Boolean results.
- String membership is case-sensitive.
- Numeric equality (not type) decides list/tuple/set membership.
- For nested sequences, the exact sub-element must exist — order-adjacent items alone don't count.
- Dictionary membership checks **keys only**.

# Python Identity Operators — Revision Notes

## Overview
- Identity operators check whether two objects share the **same memory location** (i.e., are actually the same object), not just equal in value.
- `id(x)` returns an object's memory address — used to verify identity.
- Two operators: `is` and `is not` — opposite results.

## `is` Operator
- Returns `True` if both operands point to the **same object** in memory (`id(a) == id(b)`).

## `is not` Operator
- Returns `True` if both operands do **not** point to the same object (`id(a) != id(b)`).

```python
a = [1, 2, 3, 4, 5]
b = [1, 2, 3, 4, 5]   # separate object, same content
c = a                  # c points to the same object as a

a is c        # True  → same memory location
a is b        # False → different objects, even though values match
a is not b    # True
a is not c    # False
```

## Immutable Types (e.g., Strings) — Reference Sharing
- For immutable objects like strings, simple assignment (`b = a`) makes both names point to the **same** object.
```python
a = "TutorialsPoint"
b = a
a is b        # True — id(a) == id(b)
b is not a    # False
```

## Lists/Tuples — Independent Objects
- Two separately created lists/tuples with **identical content** are still **different objects** in memory.
```python
a = [1, 2, 3]
b = [1, 2, 3]
a is b        # False — different id(), despite same values
b is not a    # True
```
- Reason: a list/tuple stores **references (addresses) to its items**, not the items themselves. `a` and `b` are separate container objects, even though the individual elements inside them (`1`, `2`, `3`) may share the same underlying integer objects (`id(a[0]) == id(b[0])`, etc.).

## Key Points to Remember
- `is` / `is not` compare **identity** (memory location), not equality of value — use `==` for value comparison.
- Assigning one variable to another (`b = a`) makes them refer to the same object → `is` gives `True`.
- Creating two separate objects with equal content (e.g., two lists) → `is` gives `False`, even though the elements inside may individually share identity.
- Always opposite results: `a is b` ⇔ `not (a is not b)`.

# Python Operator Precedence Table

The following table lists all the operators in Python in decreasing order of precedence (highest at top, lowest at bottom). Operators listed in the same row have the same precedence.

| Sr.No. | Operator(s) | Description |
|---|---|---|
| 1 | `()`, `[]`, `{}` | Parentheses and braces |
| 2 | `[index]`, `[index:index]` | Subscription, slicing |
| 3 | `await x` | Await expression |
| 4 | `**` | Exponentiation |
| 5 | `+x`, `-x`, `~x` | Positive, negative, bitwise NOT |
| 6 | `*`, `@`, `/`, `//`, `%` | Multiplication, matrix multiplication, division, floor division, remainder |
| 7 | `+`, `-` | Addition and subtraction |
| 8 | `<<`, `>>` | Left shift, right shift |
| 9 | `&` | Bitwise AND |
| 10 | `^` | Bitwise XOR |
| 11 | `\|` | Bitwise OR |
| 12 | `in`, `not in`, `is`, `is not`, `<`, `<=`, `>`, `>=`, `!=`, `==` | Comparisons, including membership and identity tests |
| 13 | `not x` | Boolean NOT |
| 14 | `and` | Boolean AND |
| 15 | `or` | Boolean OR |
| 16 | `if ... else` | Conditional expression |
| 17 | `lambda` | Lambda expression |
| 18 | `:=` | Walrus operator (assignment expression) |


# Python Comments – Quick Notes

**Purpose:** Explain code for humans; ignored by the interpreter.

## Types

### 1. Single-line
Starts with `#`
- Standalone: `# comment` on its own line
- Inline: `code  # comment`

### 2. Multi-line
No dedicated syntax — two common ways:
- Consecutive `#` lines
- Triple-quoted strings (`'''...'''` or `"""..."""`) not assigned to a variable

### 3. Docstrings
Documentation comments
- Triple-quoted string placed right after `def`, `class`, or at the start of a module
- Accessed via `func.__doc__` or `help(func)`

## Key Point
Docstrings are the only comment type Python can access programmatically.

# Revision Notes: User Input & Output in Python

## 1. Why Input is Needed
- Every interactive application needs a way to accept input.
- Input can come via console (`sys.stdin`), GUI, or web interface.
- **Scripted mode** (saving as `.py` and running) is preferred over interactive mode for repeated execution.

## 2. Python Input Functions
Python has **two** built-in input functions:
- `input()` — used in Python 3.x
- `raw_input()` — used in Python 2.7 (renamed to `input()` in Python 3.6)

## 3. Basic `input()` Function

**Syntax:**
```python
var = input()
```
- Waits for user to type data and press **Enter**.
- Input is stored as a **string**.

**Example (without prompt):**
```python
name = input()
city = input()
print("Hello My name is", name)
print("I am from ", city)
```

**Example (with prompt text):**
```python
name = input("Enter your name : ")
city = input("Enter your city : ")

print("Hello My name is", name)
print("I am from ", city)
```
Output:
```
Enter your name: Praveen Rao
Enter your city: Bengaluru
Hello My name is Praveen Rao
I am from Bengaluru
```

## 4. `raw_input()` Function (Python 2.7 only)

**Syntax:**
```python
var = raw_input([prompt text])
```
```python
name = raw_input("Enter your name - ")
city = raw_input("Enter city name - ")
print("Hello My name is", name)
print("I am from ", city)
```

## 5. Numeric Input — The Type Casting Problem

By default, `input()` **always returns a string** — even if the user types numbers.

**Buggy example:**
```python
width = input("Enter width : ")
height = input("Enter height : ")

area = width*height   # Error!
print("Area of rectangle = ", area)
```
**Error:**
```
TypeError: can't multiply sequence by non-int of type 'str'
```
This fails because `width` and `height` are strings, and strings can't be multiplied together.

## 6. Fixing with `int()` and `float()`

- `int()` → converts string to integer
- `float()` → converts string to float

**Two-step conversion:**
```python
w = input("Enter width : ")
width = int(w)

h = input("Enter height : ")
height = int(h)
```

**Combined (one-line) conversion — preferred style:**
```python
width = int(input("Enter width : "))
height = int(input("Enter height : "))

area = width*height
print("Area of rectangle = ", area)
```
Output:
```
Enter width: 20
Enter height: 30
Area of rectangle = 600
```

**Using `float()` for decimal values:**
```python
amount = float(input("Enter Amount : "))
rate = float(input("Enter rate of interest : "))

interest = amount*rate/100
print("Amount: ", amount, "Interest: ", interest)
```
Output:
```
Enter Amount: 12500
Enter rate of interest: 6.5
Amount: 12500.0 Interest: 812.5
```

## 7. The `print()` Function

- Built-in function to display output on console (`sys.stdout`).
- Multiple expressions inside `print()` must be separated by **commas**.

```python
a = "Hello World"
b = 100
c = 25.50
print(b, c, b-c)
print(pow(100, 0.5), pow(c, 2))
```
- `pow(x, 0.5)` → square root of x
- `pow(x, 2)` → square of x

### `sep` Parameter
- By default, comma-separated items in `print()` are separated by a **space**.
- Use `sep=` to define a custom separator.

```python
city = "Hyderabad"
state = "Telangana"
country = "India"
print(city, state, country, sep=',')
```
Output:
```
Hyderabad,Telangana,India
```

### `end` Parameter
- By default, `print()` ends with a **newline (`\n`)**, so each `print()` output goes to a new line.
- Use `end=` to change this behavior (e.g., to keep output on the same line).

```python
print("City:", city, end=" ")
print("State:", state)
```
Output:
```
City: Hyderabad State: Telangana
```

## 8. Key Takeaways (Quick Revision)

| Concept | Key Point |
|---|---|
| `input()` | Always returns a **string** |
| `raw_input()` | Python 2.7 version of `input()` |
| `int(input())` | Convert input to integer |
| `float(input())` | Convert input to float |
| `print()` default separator | Space `" "` |
| `print()` default line ending | Newline `"\n"` |
| `sep=` | Custom separator between printed items |
| `end=` | Custom ending character (default is newline) |

# Python If-Elif-Else Example

```python
x = 10

if x > 10:        # runs if condition is true
    print("Greater")
elif x == 10:     # checked if first condition fails
    print("Equal")
else:             # runs if all above fail
    print("Smaller")


# Python `match-case` — Quick Revision Notes

## What is it?
- Introduced in **Python 3.10**.
- Compares a value against several patterns (`case` blocks) and runs the **first match**.
- Similar to `switch-case` (C/C++/Java) but closer to pattern matching in **Rust/Haskell**.

## Basic Syntax
```python
match variable_name:
    case 'pattern1': statement1
    case 'pattern2': statement2
    case _: default_statement   # wildcard, runs if nothing else matches
```

## 1. Simple Matching
```python
def weekday(n):
    match n:
        case 0: return "Monday"
        case 1: return "Tuesday"
        case _: return "Invalid day number"
```
- `case _` = **wildcard**, acts as the "else" / default.

## 2. Combining Cases (`|` = OR)
```python
def access(user):
    match user:
        case "admin" | "manager": return "Full access"
        case "Guest": return "Limited access"
        case _: return "No access"
```
- Use `|` when multiple values need the **same result**.

## 3. Matching Lists (with `*` for variable items)
```python
def greeting(details):
    match details:
        case [time, name]:
            return f'Good {time} {name}!'
        case [time, *names]:          # * captures remaining items
            for name in names:
                print(f'Good {time} {name}!')
```
- `[time, name]` → matches exactly 2 items.
- `[time, *names]` → matches 2+ items; extra ones go into `names` as a list.

## 4. Conditional Matching (`if` inside `case`)
```python
def intr(details):
    match details:
        case [amt, duration] if amt < 10000:
            return amt*10*duration/100
        case [amt, duration] if amt >= 10000:
            return amt*15*duration/100            
```
- Add an `if` guard after the pattern for extra conditions.

## Key Points to Remember
| Feature | Symbol | Purpose |
|---|---|---|
| Wildcard | `_` | Default/catch-all case |
| OR combine | `\|` | Multiple values → same action |
| Unpack list | `*name` | Capture remaining elements |
| Guard condition | `if` | Extra condition on a pattern |

**One-line summary:** `match-case` = smarter `switch` that can also unpack sequences and add conditions.

# Python `for` Loop — Quick Revision Notes

## What is it?
- Loops over items of any **sequence** (list, tuple, string) or **iterable** (dict, range).
- Runs the same block of code once for **each item**.

## Basic Syntax
```python
for iterating_var in sequence:
    statement(s)
```
- `iterating_var` takes the value of each item, one at a time.
- Loop ends when the sequence is exhausted.

## 1. `for` with Strings
- A string = sequence of characters → loop over each character.
```python
for char in "hello":
    if char not in 'aeiou':
        print(char, end='')
```
→ prints only non-vowel characters.

## 2. `for` with Tuples
```python
numbers = (34,54,67,21,78)
total = 0
for num in numbers:
    total += num
print("Total =", total)
```
- Works because tuples are indexed sequences.

## 3. `for` with Lists
```python
numbers = [34,54,67,21,78]
for num in numbers:
    if num % 2 == 0:
        print(num)
```
- Same idea — traverse each item, apply a condition.

## 4. `for` with `range()`
```python
range(start, stop, step)
```
| Param | Meaning | Default |
|---|---|---|
| start | first value | 0 |
| stop | loop runs till stop−1 | required |
| step | increment | 1 |

```python
for num in range(5):        # 0 1 2 3 4
for num in range(10, 20):   # 10 ... 19
for num in range(1, 10, 2): # 1 3 5 7 9
```

## 5. `for` with Dictionaries
- Dicts have **no positional index**, but are still iterable.
- Plain `for x in dict` → gives **keys** only.
```python
numbers = {10:"Ten", 20:"Twenty"}
for x in numbers:
    print(x, ":", numbers[x])   # access value via key
```
- Useful dict methods (all return iterable "view objects"):
  - `.keys()` → keys only
  - `.values()` → values only
  - `.items()` → (key, value) tuples
```python
for x in numbers.items():
    print(x)   # (10, 'Ten'), (20, 'Twenty') ...
```

## 6. `for...else`
- `else` block runs **only if the loop completes without hitting `break`**.
```python
for num in range(10, 20):
    for i in range(2, num):
        if num % i == 0:
            print(num, "=", i, "*", num//i)
            break
    else:
        print(num, "is a prime number")
```
- Classic use case: **prime number check** — if no factor breaks the inner loop, `else` confirms it's prime.

## Key Points to Remember
| Concept | Note |
|---|---|
| Works on | list, tuple, string, dict, range — anything iterable |
| Dict default iteration | over **keys** |
| `range(start, stop, step)` | stop is **exclusive** |
| `for...else` | `else` skipped if `break` is hit |

**One-line summary:** `for` loop = go through each item of a sequence/iterable and run the block; pair with `else` to detect "loop finished without breaking."

# Python `for...else` Loop — Quick Revision Notes

## What is it?
- `for` loop can have an optional **`else` block**.
- `else` runs **only if the loop finishes all iterations normally** — i.e., **no `break`** was hit.
- If `break` occurs → `else` is **skipped**.

## Basic Syntax
```python
for variable_name in iterable:
    # loop statements
else:
    # runs only if loop completed without break
```

## 1. Normal Completion (no break)
```python
for count in range(6):
    print("Iteration no.", count)
else:
    print("for loop over. Now in else block")
print("End of for loop")
```
- Loop runs fully → `else` executes → then code after the loop runs.

## 2. For-Else Without `break`
```python
for i in ['T', 'P']:
    print(i)
else:
    print("ForLoop-else statement successfully executed")
```
- No `break` anywhere → `else` always executes.

## 3. For-Else With `break`
```python
for i in ['T', 'P']:
    print(i)
    break
else:
    print("Loop-else statement successfully executed")
```
Output:
```
T
```
- Loop stops at first item due to `break` → `else` is **completely skipped**.

## 4. For-Else With `break` + `if` Condition
```python
def positive_or_negative():
    for i in [5, 6, 7]:
        if i >= 0:
            print("Positive number")
        else:
            print("Negative number")
            break
    else:
        print("Loop-else Executed")
```
- All numbers `[5,6,7]` are positive → loop never hits `break` → `else` runs at the end (`"Loop-else Executed"`).
- If any number were negative, `break` would fire → `else` would be skipped.

## Key Points to Remember
| Situation | Does `else` run? |
|---|---|
| Loop completes all iterations | ✅ Yes |
| Loop exits early via `break` | ❌ No |
| No `break` statement used at all | ✅ Yes (always) |

**One-line summary:** `for...else` → `else` = "loop finished **without interruption**." Think of it as a **"no-break confirmation"** block, often used to check conditions like primality or search success.

# Python `while` Loop — Quick Revision Notes

## What is it?
- Repeats a block of statements **as long as a condition (boolean expression) is True**.
- Stops the moment the condition becomes **False** → control moves to the next line after the loop.

## Basic Syntax
```python
while expression:
    statement(s)
```
- Indentation groups statements into the loop's block (Python uses indentation, not `{}`).
- "True" = any non-zero value.

## Example 1 — Basic Counter
```python
count = 0
while count < 5:
    count += 1
    print("Iteration no.", count)
print("End of while loop")
```
- Runs 5 times (count = 1 to 5), then exits when `count < 5` is False.

## Example 2 — Condition Based on Input
```python
var = '0'
while var.isnumeric() == True:
    var = input("enter a number..")
    if var.isnumeric() == True:
        print("Your input", var)
```
- Loop continues as long as input is numeric; stops on first non-numeric entry.

## Infinite `while` Loop
- Occurs when the condition **never becomes False**.
```python
var = 1
while var == 1:   # condition always True → infinite loop
    num = int(input("Enter a number: "))
    print("You entered:", num)
```
- Must be stopped manually (e.g., `CTRL+C`).
- **Useful case:** server programs that must run continuously to keep listening for clients.

## `while...else`
- Like `for...else`: `else` block runs when the condition becomes **False normally** (loop wasn't broken out of).
```python
count = 0
while count < 5:
    count += 1
    print("Iteration no.", count)
else:
    print("While loop over. Now in else block")
```
- Same rule as `for-else`: if a `break` were used inside the loop, `else` would be **skipped**.

## Single-Statement Suites
- If the loop body is just **one statement**, it can be written on the same line as `while`.
```python
flag = 0
while (flag): print("Given flag is really true!")
print("Good bye!")
```
- Since `flag = 0` (False), loop body never runs → prints only "Good bye!".
- Changing `flag = 1` → infinite loop (need `CTRL+C` to stop).

## Key Points to Remember
| Concept | Note |
|---|---|
| Loop runs while | condition is **True** |
| Loop stops when | condition becomes **False** |
| Infinite loop | condition never turns False |
| `while...else` | `else` skipped only if `break` used |
| One-liner | allowed if body = single statement |

**One-line summary:** `while` loop = repeat until condition fails; watch out for infinite loops, and use `else` to detect a "clean" (non-`break`) exit.

# Python `pass` Statement — Quick Revision Notes

## What is it?
- A **null statement** — does absolutely nothing when executed.
- Used when a statement is **syntactically required** but no action is needed.
- Acts as a **placeholder** for code to be written later, preventing a `SyntaxError`.

## Basic Syntax
```python
pass
```

## Where it's Used
- Inside **functions/classes** whose implementation isn't written yet.
- Inside **loops** (`for`, `while`) or `if` blocks as a placeholder.

## Example — Inside a Loop
```python
for letter in 'Python':
    if letter == 'h':
        pass
        print('This is pass block')
    print('Current Letter :', letter)
print("Good bye!")
```
- When `letter == 'h'`, `pass` does nothing → execution just moves to the next line (`print('This is pass block')`).
- `pass` itself has **zero effect** on the flow — it's just a filler.

## Infinite Loop with `pass`
```python
while True: pass
# Ctrl-C to stop
```
- Loop body = just `pass` → does nothing, forever.
- Common way to write a **"do nothing" infinite loop** (e.g., as a temporary stub).

## `...` (Ellipsis) as an Alternative
- Python 3.x allows **`...`** (three dots) in place of `pass`.
- Same purpose: placeholder for code to be filled in later.
```python
def func1():
    ...        # alternative to pass

def func2(): ...   # works on same line too

func1()   # does nothing
func2()   # does nothing
```

## Key Points to Remember
| Feature | Detail |
|---|---|
| Effect | None — does nothing |
| Purpose | Placeholder to avoid `SyntaxError` |
| Common use | Empty function/class bodies, loop stubs |
| Alternative | `...` (Ellipsis), Python 3.x only |

**One-line summary:** `pass` = "do nothing" placeholder that keeps your code syntactically valid while you plan to fill in logic later.

# Python Functions — Quick Revision Notes

## What is a Function?
- A reusable block of code that performs a specific task.
- Gives **modularity** + **code reuse**.

## Types of Functions
| Type | Example |
|---|---|
| Built-in | `print()`, `len()`, `sum()`, `int()` |
| Built-in module functions | Need `import` first |
| User-defined | Functions you write yourself |

## Defining a Function
```python
def function_name(parameters):
    "docstring (optional)"
    function_suite
    return [expression]
```
- Starts with `def` + name + `()`.
- Body indented after `:`.
- `return` sends a value back; `return` with nothing = `return None`.
- Parameters are **positional by default** (order matters).

### Example
```python
def greetings():
    print("Hello World")
    return
```

## Calling a Function
```python
def printme(str):
    print(str)
    return

printme("First call")
printme("Second call")
```
- Call by name; pass arguments in `()` if required, else leave empty.

## Pass by Reference vs Value
- Python passes **by reference** — both actual & formal argument point to the **same object** (`id()` is same when passed).
- Behavior differs by **mutability**:

### Immutable objects (int, str, tuple)
```python
def testfunction(arg):
    arg = arg + 1     # creates a NEW object

var = 10
testfunction(var)
print(var)   # still 10 — unchanged
```
- Reassigning inside function → new object created → original untouched.

### Mutable objects (list, dict)
```python
def testfunction(arg):
    arg.append(100)   # modifies SAME object

var = [10, 20, 30, 40]
testfunction(var)
print(var)   # [10, 20, 30, 40, 100] — changed!
```
- Modifying in-place → changes reflect in original variable.

## Function Arguments
- **Formal parameters** = variables in function definition.
- **Actual arguments** = values passed when calling.
```python
def greetings(name):
    print("Hello {}".format(name))

greetings("Samay")   # Hello Samay
greetings("Steven")  # Hello Steven
```

## Key Points to Remember
| Concept | Note |
|---|---|
| Definition keyword | `def` |
| Return nothing | `return` = `return None` |
| Pass mechanism | Always by reference (same `id()`) |
| Immutable + reassign | New object → original unchanged |
| Mutable + in-place change | Original object changes too |

**One-line summary:** Functions = reusable code blocks; Python always passes by reference, but immutables "look" unchanged because reassignment creates a new object, while mutables truly change if modified in-place.

# Python Default Arguments — Quick Revision

## What
- A default argument is a value assigned to a parameter in the function definition.
- Used automatically **if no value is passed** for that argument in the call.
- If a value **is** passed, it overrides the default.

```python
def showinfo(name, city="Hyderabad"):
    print("Name:", name)
    print("City:", city)

showinfo(name="Ansh", city="Delhi")   # City: Delhi (override)
showinfo(name="Shrey")                # City: Hyderabad (default used)
```

## Key Rule
- Default arguments **must come after** non-default arguments in the function signature.
  ```python
  def fn(a, b=10):    # OK
  def fn(a=10, b):    # SyntaxError
  ```

## Omitting Later Arguments
```python
def percent(phy, maths, maxmarks=200):
    return (phy + maths) * 100 / maxmarks

percent(60, 70)        # 65.0  -> uses default maxmarks=200
percent(40, 46, 100)   # 86.0  -> overrides default
```

## ⚠️ Mutable Default Argument Trap
- Default values are evaluated **once**, at function *definition* time — not on every call.
- If the default is a **mutable object** (list, dict, set) and the function mutates it, changes **persist across calls**.

```python
def fcn(nums, numericlist=[]):
    numericlist.append(nums + 1)
    print(numericlist)

fcn(66)   # [67]
fcn(68)   # [67, 69]      <-- same list reused!
fcn(70)   # [67, 69, 71]
```

### Why
- The list is created **once** when `def` runs, and every call without an explicit `numericlist` argument reuses that **same object** in memory.

### Safe Fix
```python
def fcn(nums, numericlist=None):
    if numericlist is None:
        numericlist = []
    numericlist.append(nums + 1)
    print(numericlist)
```

## One-Line Takeaways
- Default args → fallback values when call omits them.
- Must follow non-default args in definition order.
- Immutable defaults (int, str, tuple) = safe.
- Mutable defaults (list, dict) = evaluated once → shared/persisted state bug. Use `None` + init inside function instead.

# Python Keyword Arguments — Quick Revision

## What
- Keyword (named) arguments let you pass values by explicitly naming the parameter.
- Parameter names in the function definition act as the keywords.

```python
def printinfo(name, age):
    print("Name:", name)
    print("Age:", age)

printinfo("Naveen", 29)          # positional
printinfo(name="miki", age=30)   # keyword
```

## Order Doesn't Matter (for keyword args)
- Positional arguments are assigned strictly by position/order.
- Keyword arguments can be passed in **any order** — Python matches by name, not position.

```python
def division(num, den):
    print(num / den)

division(10, 5)            # positional -> num=10, den=5 -> 2.0
division(5, 10)             # positional -> num=5, den=10 -> 0.5

division(num=10, den=5)     # keyword -> 2.0
division(den=5, num=10)     # keyword, reordered -> still 2.0
```

## Mixed Calling
- You can combine positional and keyword arguments in one call.
- **Rule:** all positional arguments must come **before** any keyword arguments.

```python
division(10, den=5)     # OK   -> positional first, keyword after
division(num=5, 10)     # ERROR -> keyword before positional
```

```
SyntaxError: positional argument follows keyword argument
```
*(Older Python versions phrase it as "non-keyword arg after keyword arg" — same rule.)*

## One-Line Takeaways
- Keyword args = call by parameter name, not position.
- Order is irrelevant when using keyword args.
- Mixed calls allowed, but **positional must precede keyword** — otherwise `SyntaxError`.

# Python Keyword-Only Arguments — Quick Revision

## What
- Normally, keyword arguments are **optional** — you can pass values positionally or by name.
- A **keyword-only** argument *forces* the caller to pass it by name — positional passing is not allowed.
- Marked by placing an asterisk **`*`** in the parameter list; everything **after** the `*` must be passed as keyword.

## Built-in Example: `print()`
- `sep` in `print()` is keyword-only.

```python
print("Hello", "World", sep="-")
# Hello-World   (correct, keyword used)

print("Hello", "World", "-")
# Hello World -   (wrong result — "-" treated as another value to print,
#                  not as the separator)
```

## User-Defined Keyword-Only Argument
- Put `*` **before** the argument(s) that must be keyword-only.

```python
def intr(amt, *, rate):
    val = amt * rate / 100
    return val

interest = intr(1000, rate=10)   # OK — rate passed by keyword
print(interest)                   # 100.0
```

## Error Without Keyword
```python
interest = intr(1000, 10)   # rate passed positionally -> not allowed
```
```
TypeError: intr() takes 1 positional argument but 2 were given
```
- Everything before `*` (here, `amt`) can still be positional.
- Everything after `*` (here, `rate`) **must** be named explicitly.

## One-Line Takeaways
- `*` in the parameter list marks the start of keyword-only arguments.
- Args after `*` → must always be called by name.
- Args before `*` → can be positional or keyword, as usual.
- Calling a keyword-only arg positionally → `TypeError`.

# Python Positional Arguments — Quick Revision

## What
- Variables listed in parentheses when **defining** a function = **formal arguments**, also called **positional arguments**.
- A function can be defined with any number of formal arguments.

## Rules While Calling
- All arguments are **required** (unless defaults are used).
- The **number** of actual arguments must equal the number of formal arguments.
- Values are picked up **in order of definition** (position matters).
- The **type** of actual argument must be compatible with how it's used inside the function.
- Formal and actual argument **names need not match**.

## Example 1 — Basic Usage
```python
def add(x, y):
    z = x + y
    print("x={} y={} x+y={}".format(x, y, z))

a = 10
b = 20
add(a, b)
```
```
x=10 y=20 x+y=30
```
- `a` → `x` (10), `b` → `y` (20) — matched by **position**, not name.

## Example 2 — Too Few Arguments
```python
def add(x, y):
    z = x + y
    print(z)

a = 10
add(a)
```
```
TypeError: add() missing 1 required positional argument: 'y'
```

## Example 3 — Too Many Arguments
```python
def add(x, y):
    z = x + y
    print("x={} y={} x+y={}".format(x, y, z))

add(10, 20, 30)
```
```
TypeError: add() takes 2 positional arguments but 3 were given
```

## Example 4 — Type Mismatch
```python
def add(x, y):
    z = x + y
    print(z)

a = "Hello"
b = 20
add(a, b)
```
```
TypeError: can only concatenate str (not "int") to str
```

## Positional vs Keyword Arguments

| Positional Argument | Keyword Argument |
|---|---|
| Only the **position** (order) is used to pass data | Passed in `name=value` form |
| Order **must match** function declaration | Order **can be changed** |
| Syntax: `function(param1, param2, ...)` | Syntax: `function(param1=value1, ...)` |

## One-Line Takeaways
- Positional args → matched strictly by **order**, not name.
- Count mismatch → `TypeError: missing/too many positional arguments`.
- Type mismatch → runtime `TypeError` depending on the operation.
- Keyword args trade strict ordering for explicit naming.

# Positional-Only Arguments — Revision Notes

## What They Are
- Arguments that **cannot** be passed using keyword syntax — only by position.
- Marked using a forward slash `/` in the function definition.
- All parameters **before** `/` are positional-only.

## Syntax
```python
def func(arg1, arg2, /):
    ...
```

## Key Example — Python's `input()`
```python
input(prompt="")
```
- `prompt` looks like a keyword, but it's positional-only.
- Calling `input(prompt="Enter name")` → **TypeError**.

## Basic Example
```python
def intr(amt, rate, /):
    val = amt * rate / 100
    return val

print(intr(316200, 4))   # ✅ Works → 12648.0
print(intr(amt=1000, rate=10))  # ❌ TypeError
```

**Error if keywords used:**
```
TypeError: intr() got some positional-only arguments passed as keyword arguments: 'amt, rate'
```

## Mixed Argument Types
```python
def myfunction(x, /, y, *, z):
    print(x, y, z)

myfunction(10, y=20, z=30)   # ✅
myfunction(10, 20, z=30)     # ✅
```

| Symbol | Meaning |
|--------|---------|
| Before `/` | Positional-only |
| Between `/` and `*` | Normal (positional or keyword) |
| After `*` | Keyword-only |

## Quick Recall Points
- `/` → marks end of positional-only section.
- `*` → marks start of keyword-only section.
- Both can be combined in one function signature.
- Useful when argument names may change later without breaking calling code, or to enforce clean, unambiguous calls (like built-ins do).

# Arbitrary Arguments — Revision Notes (*args, **kwargs)

## What They Are
- Used when a function must accept a **variable number of arguments**.
- `*args` → arbitrary **positional** arguments (collected as a **tuple**).
- `**kwargs` → arbitrary **keyword** arguments (collected as a **dictionary**).

## 1. Arbitrary Positional Arguments (`*args`)
```python
def add(*args):
    s = 0
    for x in args:
        s = s + x
    return s

print(add(10,20,30,40))  # 100
print(add(1,2,3))        # 6
```
- `args` becomes a **tuple** of all passed values.

## 2. Required Argument + `*args`
```python
def avg(first, *rest):
    second = max(rest)
    return (first + second) / 2

print(avg(40,30,50,25))  # 45.0
```
- `first` is mandatory; remaining values go into `rest` (tuple).

## 3. Arbitrary Keyword Arguments (`**kwargs`)
```python
def addr(**kwargs):
    for k, v in kwargs.items():
        print("{}:{}".format(k, v))

addr(Name="John", City="Mumbai")
addr(Name="Raam", City="Mumbai", ph_no="9123134567", PIN="400001")
```
- `kwargs` becomes a **dictionary** of key:value pairs.
- Traverse with `.items()`.

## 4. Mixed: Required + `**kwargs`
```python
def percent(math, sci, **optional):
    s = math + sci
    for k, v in optional.items():
        s = s + v
    return s / (len(optional) + 2)

result = percent(math=80, sci=75, Eng=70, Hist=65, Geo=72)
print("percentage:", result)  # 72.4
```

## Argument Order Rule (Important for Exams)
```
def func(pos1, pos2, *args, kw1, kw2, **kwargs):
```
Order must be:
1. Normal positional/keyword arguments
2. `*args` (arbitrary positional)
3. Keyword-only arguments
4. `**kwargs` (arbitrary keyword) — **always last**

## Quick Recall Points
| Symbol | Collects As | Use Case |
|--------|------------|----------|
| `*args` | Tuple | Unknown number of positional values |
| `**kwargs` | Dictionary | Unknown number of named values |
| Required args | — | Must come before `*args`/`**kwargs` |

- `*args` and `**kwargs` are just conventional names — any identifier works (e.g., `*nums`, `**info`), but `args`/`kwargs` is the standard convention.
- `**kwargs` must always be the **last** parameter in the definition.

# Variable Scope — Revision Notes

## What Is Scope?
- The **region** where a variable is accessible.
- Depends on **where** the variable is defined.
- Three types: **Local**, **Global**, **Nonlocal**.

## 1. Local Variables
- Defined **inside** a function/block.
- Accessible only within that function.
- Different functions can have local variables with the **same name**.

```python
def myfunction():
    a = 10
    b = 20
    return a + b

print(myfunction())
```
```
30
```

## 2. Global Variables
- Defined **outside** any function.
- Accessible from **anywhere** in the program (inside and outside functions).

```python
name = 'TutorialsPoint'
marks = 50

def myfunction():
    print("name:", name)
    print("marks:", marks)

myfunction()
```

## 3. Nonlocal Variables
- Used in **nested functions**.
- `nonlocal` keyword lets an inner function **modify** a variable from its enclosing (outer) function.

```python
def yourfunction():
    a = 5
    b = 6
    def myfunction():
        nonlocal a
        nonlocal b
        a = 10
        b = 20
        return a + b
    print(myfunction())

yourfunction()   # 30
```

## Namespaces
| Namespace | Contains | Lifetime |
|-----------|----------|----------|
| Built-in | Built-in functions/exceptions | Entire interpreter session |
| Global | Names in main program | While program runs |
| Local | Names inside a function | While function runs |

- Namespaces are **nested** (Local → Global → Built-in).
- A variable in an inner namespace **cannot** be accessed from an outer one.

## `globals()` and `locals()`
- `globals()` → dictionary of the **global** namespace.
- `locals()` → dictionary of the **current local** namespace.
- Access values: `globals()['name']` or `locals().get('a')`.

```python
def myfunction():
    a = 10
    b = 20
    c = a + b
    print(locals())   # {'a': 10, 'b': 20, 'c': 30}
myfunction()
```

## Namespace Conflicts (Important!)

**Rule: Local takes priority over global (inside the function).**
```python
marks = 50
def myfunction():
    marks = 70   # local, shadows global
    print(marks)
myfunction()      # 70
print(marks)      # 50
```

**Modifying a global var without `global` keyword → Error**
```python
marks = 50
def myfunction():
    marks = marks + 20   # UnboundLocalError!
```
> Python treats `marks` as local (because of assignment) *before* it's used → error.

**Correct ways to modify a global variable inside a function:**
```python
var1 = 50
var2 = 60
def myfunction():
    globals()['var1'] = globals()['var1'] + 10   # method 1
    global var2                                   # method 2
    var2 = var2 + 20

myfunction()
print(var1, var2)   # 60 80
```

**Accessing a local variable outside its function → NameError**
```python
def myfunction(x, y):
    total = x + y
    return total

myfunction(50, 60)
print(total)   # NameError: name 'total' is not defined
```

## Quick Recall Points
- Local → inside function only.
- Global → whole program.
- Nonlocal → inner function accessing/modifying outer (enclosing) function's variable.
- Local variable **shadows** global variable of the same name inside a function.
- Assigning to a name inside a function makes it **local by default** — use `global`/`nonlocal` to override.
- `globals()` / `locals()` return **dictionaries** of current namespace symbols.

# Function Annotations — Revision Notes

## What Are Annotations?
- Add **explanatory metadata** to function arguments and return type.
- **Not enforced** by the Python interpreter — ignored at runtime.
- Mainly help IDEs, documentation, and static type checkers (e.g., `mypy`).
- Introduced via **PEP 3107**.
- Better than docstrings for staying in sync when function signature changes.
- Syntax: `argument: annotation` (colon after argument name).

## 1. Basic Annotation (Data Type)
```python
def myfunction(a: int, b: int):
    c = a + b
    return c

print(myfunction(10, 20))          # 30
print(myfunction("Hello ", "Python"))  # Hello Python
```
> Python is **dynamically typed** — annotations don't enforce type checking. Wrong types still run fine.

## 2. Annotation With Return Type
- Use `->` after the parentheses, before the colon.
```python
def myfunction(a: int, b: int) -> int:
    c = a + b
    return c

print(myfunction(56, 88))              # 144
print(myfunction.__annotations__)
# {'a': <class 'int'>, 'b': <class 'int'>, 'return': <class 'int'>}
```

## 3. Annotation With Expression (Not Just Data Types)
- Any valid Python expression can be an annotation (e.g., a string description).
```python
def total(x: 'marks in Physics', y: 'marks in chemistry'):
    return x + y

print(total(86, 88))            # 174
print(total.__annotations__)
# {'x': 'marks in Physics', 'y': 'marks in chemistry'}
```

## 4. Annotation With Default Arguments
- Format: `arg: annotation = default_value`
- Default arguments must still come **after** required arguments.
```python
def myfunction(a: "physics", b: "Maths" = 20) -> int:
    c = a + b
    return c

print(myfunction(10))   # 30
print(myfunction.__annotations__)
# {'a': 'physics', 'b': 'Maths', 'return': <class 'int'>}
```

## 5. Annotations With `*args` and `**kwargs`
```python
def myfunction(*args: "arbitrary args", **kwargs: "arbitrary keyword args") -> int:
    pass

print(myfunction.__annotations__)
# {'args': 'arbitrary args', 'kwargs': 'arbitrary keyword args', 'return': <class 'int'>}
```

## 6. Multiple Annotations per Argument (Using a Dict)
- Pass a `dict(...)` as the annotation to attach multiple metadata fields.
```python
def division(num: dict(type=float, msg='numerator'),
             den: dict(type=float, msg='denominator')) -> float:
    return num / den

print(division.__annotations__)
# {'num': {'type': <class 'float'>, 'msg': 'numerator'},
#  'den': {'type': <class 'float'>, 'msg': 'denominator'},
#  'return': <class 'float'>}
```

## The `__annotations__` Attribute
- Every function is an **object**; `__annotations__` is one of its built-in attributes (check with `dir(function_name)`).
- It's a **dictionary**: keys = argument names (+ `'return'`), values = their annotations.

## Quick Recall Points
- Annotation syntax: `arg: expr`, return syntax: `-> expr`.
- **Never enforced at runtime** — purely metadata/documentation.
- Can be a type, a string, or even a `dict()` for multiple metadata fields.
- Accessible via `function.__annotations__` (a dictionary).
- Works with normal args, default args, `*args`, and `**kwargs`.

# Python Modules — Quick Notes

## What is a Module?
A file (`.py`) containing functions, classes, variables — reusable in other programs via `import`.

```python
import math
print(math.sqrt(100))   # 10.0
```

## Types of Modules
- **Built-in** → come with Python (e.g., `os`, `math`, `re`, `random`, `sys`, `json`, `datetime`, `itertools`).
- **User-defined** → any `.py` file you create yourself.

## Creating & Using Your Own Module
**mymodule.py**
```python
def SayHello(name):
    print(f"Hi {name}!")
```
**Use it:**
```python
import mymodule
mymodule.SayHello("Harish")   # Hi Harish!
```

## Import Variations
| Syntax | Meaning |
|---|---|
| `import mymodule` | Import whole module → call as `mymodule.func()` |
| `from mymodule import sum, average` | Import specific functions → call directly as `sum()` |
| `from mymodule import *` | Import everything (avoid — messy namespace) |
| `import mymodule as x` | Import with alias → call as `x.func()` |

```python
from mymodule import sum, average
print(sum(10,20))       # 30

import mymodule as x
print(x.power(10,2))    # 100
```

## Module Search Order
1. Current directory
2. `PYTHONPATH` directories
3. Default installation path
(All stored in `sys.path`)

## Global vs Local Inside Functions
- Assigning a variable inside a function → Python treats it as **local** by default.
- To modify a **global** variable inside a function, use `global`.

```python
Money = 2000
def AddMoney():
    global Money
    Money += 1
AddMoney()
print(Money)   # 2001
```

## Module Attributes
| Attribute | Returns |
|---|---|
| `__file__` | File path of module |
| `__doc__` | Docstring |
| `__name__` | Module name (`'__main__'` if run directly) |
| `__dict__` | Entire namespace |
| `__package__` | Package name |

## The `__name__` Trick
- Run directly → `__name__ == '__main__'`
- Imported elsewhere → `__name__ == 'module_name'`

**Use it to stop code from auto-running on import:**
```python
def sum(x,y):
    return x+y

if __name__ == "__main__":
    print(sum(10,20))   # runs only when file is executed directly
```

## `dir()` Function
Lists all names (functions/variables) defined in a module.
```python
import math
print(dir(math))   # ['acos','ceil','pi','sqrt', ...]
```

## Reloading a Module
Changes to a module file don't auto-refresh in an active session — use:
```python
import imp
imp.reload(test)
```

## Packages
A **package** = folder of modules + a special `__init__.py` file.

```
Phone/
 ├── __init__.py
 ├── Pots.py   → def Pots()
 ├── Isdn.py   → def Isdn()
 └── G3.py     → def G3()
```
**__init__.py**
```python
from Pots import Pots
from Isdn import Isdn
from G3 import G3
```
**Usage:**
```python
import Phone
Phone.Pots()
```

## One-Line Summary Table
| Term | Meaning |
|---|---|
| Module | Single `.py` file |
| Package | Folder of modules + `__init__.py` |
| `import` | Loads a module |
| `from...import` | Loads specific items |
| `__name__` | Tells if script is run directly or imported |
| `dir()` | Lists module contents |

# Packing & Unpacking — Quick Notes

## What Are They?
- **Packing** → combine multiple values into one variable (tuple/dict).
- **Unpacking** → break a collection back into individual values.
- Symbols: `*` (positional), `**` (keyword).

```python
def pack_example(*args):
    print(args)
pack_example(1, 2, 3)      # (1, 2, 3)

values = [1, 2, 3]
def unpack_example(a, b, c):
    print(a, b, c)
unpack_example(*values)    # 1 2 3
```

## Packing/Unpacking Tuples
```python
my_tuple = (1, 2, 3)   # packing
a, b, c = my_tuple     # unpacking
```

**Partial unpacking with `*`** (extra values go into a list):
```python
tup1 = (10,20,30,40,50,60)
x, *y, z = tup1
# x: 10  y: [20,30,40,50]  z: 60

*x, y, z = tup1
# x: [10,20,30,40]  y: 50  z: 60
```

## Packing Arguments (inside function definition)
| Symbol | Packs Into |
|---|---|
| `*args` | Tuple |
| `**kwargs` | Dictionary |

```python
def pack_args(*args):
    print(args)
pack_args(1,2,'a')   # (1, 2, 'a')

def pack_kwargs(**kwargs):
    print(kwargs)
pack_kwargs(name="Alice", age=30)
# {'name': 'Alice', 'age': 30}
```

## Unpacking Arguments (inside function call)
| Symbol | Unpacks |
|---|---|
| `*` | List/tuple → positional args |
| `**` | Dictionary → keyword args |

```python
def unpack_args(a, b, c):
    print(a, b, c)
values = [1,2,3]
unpack_args(*values)     # 1 2 3

def unpack_kwargs(name, age, city):
    print(name, age, city)
info = {"name":"Farhan","age":25,"city":"LA"}
unpack_kwargs(**info)    # Farhan 25 LA
```

## Real-World Example (Shopping Cart)
```python
def calculate_total(*items):
    return sum(items)

def print_invoice(customer_name, **details):
    print(f"Invoice for {customer_name}")
    for k, v in details.items():
        print(f"{k}: {v}")

order_items = [250, 100, 75]
total = calculate_total(*order_items)     # 425

order_details = {"Product":"Laptop","Qty":1,"Price":total}
print_invoice("Farhan", **order_details)
```

## Packing vs Unpacking — Comparison
| Feature | Packing | Unpacking |
|---|---|---|
| Definition | Combines multiple args into one (tuple/dict) | Breaks one collection into multiple args |
| Purpose | Accept variable number of arguments | Pass a collection dynamically as separate args |
| Symbol | `*args`, `**kwargs` (in function def) | `*list`, `**dict` (in function call) |
| Direction | Many → One | One → Many |

## Golden Rule
When using both in a function definition:
```python
def func(*args, **kwargs):
```
👉 `*args` must come **before** `**kwargs`.

## Quick Recall Points
- `*` → tuple / positional
- `**` → dict / keyword
- Packing = collecting, Unpacking = spreading out
- Order in definition: normal args → `*args` → `**kwargs`

# String Slicing — Quick Notes

## String Indexing
- String = ordered sequence of characters, index starts at **0**.
- `var[i]` → gets character at index `i`. Out-of-range → `IndexError`.

```python
var = "HELLO PYTHON"
print(var[0])   # H
print(var[7])   # Y
```

## Negative Indexing
- Last character = `-1`, counts backward from the end.

```python
print(var[-1])   # N
print(var[-5])   # Y
```

## Strings Are Immutable
```python
var[7] = "y"   # TypeError: 'str' object does not support item assignment
```

## Slicing Syntax
```python
var[x:y]   # chars from index x to y-1
```

```python
var = "HELLO PYTHON"
print(var[3:8])     # LO PY
print(var[-9:-4])   # LO PY   (negative works too)
```

## Default Index Values
| Slice | Meaning | Result |
|---|---|---|
| `var[:5]` | start defaults to 0 | `HELLO` |
| `var[6:]` | end defaults to last index | `PYTHON` |
| `var[:]` | full string | `HELLO PYTHON` |

## Invalid Range → No Error, Just Empty String
```python
print(var[7:0])   # ''  (left index > right index)
```

## Slicing Returns a New String
```python
print(var[:6][:2])   # HE  → can chain slicing
```

## Quick Recall
- `[start:end]` → excludes `end` index.
- Negative index → counts from right (`-1` = last char).
- Omit start → 0, omit end → last index.
- Slicing never errors — wrong range just gives `''`.
- Strings are **immutable** — slicing/indexing only *reads*, never modifies.

# String Modification — Quick Notes

## Key Idea
- Strings in Python are **immutable** → can't change characters in place.
- "Modifying" a string = creating a **new** string.

## Workarounds to "Modify" a String

### 1. Convert String → List → String
- Cast to list, edit with `insert()`/`append()`/`remove()`, then `''.join()` back.

```python
s1 = "WORD"
l1 = list(s1)          # ['W','O','R','D']
l1.insert(3, "L")       # ['W','O','R','L','D']
s1 = ''.join(l1)
print(s1)               # WORLD
```

### 2. Using `array` Module
- Build a Unicode array from the string, modify it, convert back with `.tounicode()`.

```python
import array as ar

s1 = "WORD"
sar = ar.array('u', s1)
sar.insert(3, "L")
s1 = sar.tounicode()
print(s1)               # WORLD
```

### 3. Using `io.StringIO`
- Treat string as an in-memory file → `seek()` to position, `write()` to overwrite, `getvalue()` to retrieve.

```python
import io

s1 = "WORD"
sio = io.StringIO(s1)
sio.seek(3)
sio.write("LD")
s1 = sio.getvalue()
print(s1)                # WORLD
```

## Quick Recall
| Method | How it Works |
|---|---|
| List conversion | `list(s)` → edit → `''.join()` |
| `array` module | `ar.array('u', s)` → edit → `.tounicode()` |
| `io.StringIO` | Treat string like a file → `seek()` + `write()` → `getvalue()` |

👉 All three **don't truly modify** the original string — they generate a **new** string object.

# String Concatenation — Quick Notes

## What Is It?
Joining two or more strings into one new string.

## 1. Using `+` Operator
```python
str1 = "Hello"
str2 = "World"
str3 = str1 + str2
print(str3)   # HelloWorld
```

## 2. Concatenate With Space
- Insert a third " " string in between.
```python
str3 = str1 + " " + str2
print(str3)   # Hello World
```

## 3. Using `*` Operator (Repetition)
- `*` repeats a string `n` times (one operand must be int).
```python
newString = "Hello" * 3
print(newString)   # HelloHelloHello
```

## 4. Using `+` and `*` Together
- `*` has **higher precedence** than `+`.
```python
str3 = str1 + str2 * 3
print(str3)   # HelloWorldWorldWorld  (World×3, then + Hello)

str4 = (str1 + str2) * 3
print(str4)   # HelloWorldHelloWorldHelloWorld (concat first, then ×3)
```

## Quick Recall
| Operator | Role | Example | Result |
|---|---|---|---|
| `+` | Concatenation | `"Hi"+"Bye"` | `HiBye` |
| `*` | Repetition | `"Hi"*3` | `HiHiHi` |
| `+` & `*` together | `*` runs first | `a+b*3` | b repeated, then joined to a |
| Parentheses | Force order | `(a+b)*3` | (a+b) repeated 3 times |

👉 Only `+` and `*` work with strings — no other arithmetic operators (`-`, `/`, etc.) are valid.

# String Formatting — Quick Notes

## Why Needed?
- `+` operator can't concatenate strings with non-string values (like numbers).
- String formatting inserts values into a string dynamically.

## 4 Ways to Format Strings

### 1. `%` Operator (old style)
```python
name = "Tutorialspoint"
print("Welcome to %s!" % name)
# Welcome to Tutorialspoint!
```
- `%s` → placeholder for string.

### 2. `format()` Method
```python
str = "Welcome to {}"
print(str.format("Tutorialspoint"))
# Welcome to Tutorialspoint
```
- `{}` → placeholder, filled by `.format()` arguments.

### 3. f-string (modern, most used)
```python
item1_price = 2500
item2_price = 300
total = f'Total: {item1_price + item2_price}'
print(total)
# Total: 2800
```
- Prefix string with `f`.
- `{}` can hold variables, expressions, even function calls.

### 4. `Template` Class (string module)
```python
from string import Template

str = "Hello and Welcome to $name !"
templateObj = Template(str)
new_str = templateObj.substitute(name="Tutorialspoint")
print(new_str)
# Hello and Welcome to Tutorialspoint !
```
- Placeholder = `$identifier`.
- Fill values using `.substitute()`.

## Quick Recall Table
| Method | Placeholder | Syntax |
|---|---|---|
| `%` operator | `%s`, `%d` etc. | `"text %s" % var` |
| `format()` | `{}` | `"text {}".format(var)` |
| f-string | `{}` | `f"text {var}"` |
| `Template` | `$name` | `Template("text $name").substitute(name=var)` |

👉 **f-strings** are the most preferred in modern Python — concise and support expressions directly.

# Escape Characters — Quick Notes

## What Is an Escape Character?
- A character preceded by `\` that has a **special meaning** (not literal).
- e.g., `\n` → newline, `\t` → tab.

## Raw Strings (`r` / `R` prefix)
- A **raw string** ignores escape sequences — treats `\` literally.

```python
normal = "Hello\nWorld"
print(normal)
# Hello
# World

raw = r"Hello\nWorld"
print(raw)
# Hello\nWorld   (no newline — printed as-is)
```

## Common Escape Sequences Table
| Sequence | Meaning |
|---|---|
| `\\` | Backslash `\` |
| `\'` | Single quote `'` |
| `\"` | Double quote `"` |
| `\n` | Newline |
| `\t` | Horizontal tab |
| `\r` | Carriage return |
| `\b` | Backspace |
| `\f` | Formfeed |
| `\a` | ASCII Bell |
| `\v` | Vertical tab |
| `\ooo` | Char with octal value |
| `\xhh` | Char with hex value |
| `\<newline>` | Backslash+newline ignored (line continuation) |

## Quick Examples
```python
print('Hello \'Python\'')     # Hello 'Python'
print("Hello \"Python\"")     # Hello "Python"
print('Hel\blo')              # Helo   (\b removes one char - backspace)
print('Hello\nPython')        # Hello (newline) Python
print('Hello\tPython')        # Hello    Python (tab)
print("hello\fworld")         # hello (formfeed) world

print("\101")   # A   (octal for 'A')
print("\x41")   # A   (hex for 'A')
```

## Quick Recall
- `\` + char → escape sequence (special meaning).
- `r"..."` → raw string → disables escape sequences.
- `\n`, `\t` → most commonly used (newline, tab).
- `\ooo` → octal char code, `\xhh` → hex char code.
- Backslash at end of line (`\` + Enter) → line continuation, ignored in output.

# Python Lists — Quick Notes

## What Is a List?
- Ordered collection, items in `[ ]`, comma-separated.
- Items **can be of different data types** (unlike arrays in C/C++/Java).
- **Mutable** — can be changed after creation.
- Index starts at **0**.

```python
list1 = ["Rohan", "Physics", 21, 69.75]
```

## Accessing Values
```python
list1 = ['physics', 'chemistry', 1997, 2000]
list2 = [1, 2, 3, 4, 5, 6, 7]

print(list1[0])      # physics
print(list2[1:5])    # [2, 3, 4, 5]
```

## Updating Lists
```python
list = ['physics', 'chemistry', 1997, 2000]
list[2] = 2001
print(list[2])   # 2001
```

## Deleting Elements
```python
list1 = ['physics', 'chemistry', 1997, 2000]
del list1[2]
print(list1)   # ['physics', 'chemistry', 2000]
```
- `del` → remove by index.
- `remove()` → remove by value (when index unknown).

## List Operations
| Expression | Result | Meaning |
|---|---|---|
| `[1,2,3] + [4,5,6]` | `[1,2,3,4,5,6]` | Concatenation |
| `['Hi!'] * 4` | `['Hi!','Hi!','Hi!','Hi!']` | Repetition |
| `3 in [1,2,3]` | `True` | Membership |

## Indexing & Slicing
```python
L = ['spam', 'Spam', 'SPAM!']
L[2]     # SPAM!   (0-based index)
L[-2]    # Spam    (negative → from right)
L[1:]    # ['Spam', 'SPAM!']
```

## Common List Methods
| Method | Purpose |
|---|---|
| `append(obj)` | Add item at end |
| `insert(index, obj)` | Insert at position |
| `extend(seq)` | Add another list's items |
| `remove(obj)` | Remove by value |
| `pop(index)` | Remove & return item (default: last) |
| `index(obj)` | First index of obj |
| `count(obj)` | Count occurrences |
| `sort()` | Sort in place |
| `reverse()` | Reverse in place |
| `copy()` | Copy the list |
| `clear()` | Empty the list |

## Built-in Functions for Lists
| Function | Purpose |
|---|---|
| `len(list)` | Length of list |
| `max(list)` | Max value |
| `min(list)` | Min value |
| `list(seq)` | Convert tuple/sequence → list |
| `cmp(list1, list2)` | Compare two lists (Python 2 only) |

## Quick Recall
- Lists = mutable, ordered, mixed data types.
- `+` → concatenate, `*` → repeat.
- Negative index → count from right.
- `del` (by index) vs `remove()` (by value).

# Change List Items — Quick Notes

## Key Idea
- Lists are **mutable** → can modify contents in place.

## 1. Change a Single Item
```python
list1[i] = newvalue
```
```python
list3 = [1, 2, 3, 4, 5]
list3[2] = 10
print(list3)   # [1, 2, 10, 4, 5]
```

## 2. Change Consecutive Items (Same Count)
```python
list1 = ["a", "b", "c", "d"]
list2 = ['Y', 'Z']
list1[1:3] = list2
print(list1)   # ['a', 'Y', 'Z', 'd']
```
- Slice `[1:3]` (2 items) replaced by 2 new items → same length.

## 3. Replace With MORE Items → List Grows
```python
list1 = ["a", "b", "c", "d"]
list2 = ['X', 'Y', 'Z']
list1[1:3] = list2
print(list1)   # ['a', 'X', 'Y', 'Z', 'd']
```
- Slice (2 items) replaced by 3 items → extra item gets **inserted**.

## 4. Replace With FEWER Items → List Shrinks
```python
list1 = ["a", "b", "c", "d"]
list2 = ['Z']
list1[1:3] = list2
print(list1)   # ['a', 'Z', 'd']
```
- Slice (2 items) replaced by 1 item → extra original item **removed**.

## Quick Recall
| Replacement Size | Effect |
|---|---|
| Same size | Direct 1-to-1 replace |
| More items | List **grows** (extra inserted) |
| Fewer items | List **shrinks** (extra removed) |

👉 Slice assignment (`list[i:j] = new_list`) can **resize** the list — unlike single-index assignment.

# Removing List Items — Micro Notes

| Method | Removes | Returns Value? |
|---|---|---|
| `remove(val)` | First occurrence of `val` | No |
| `pop(index)` | Last item, or item at `index` | Yes |
| `clear()` | All items | No |
| `del list[i]` | Item at index `i` | No |
| `del list[i:j]` | Range of items | No |

```python
list1 = ["Rohan", "Physics", 21, 69.75]
list1.remove("Physics")   # ['Rohan', 21, 69.75]

list2 = [25.5, True, -55, 1+2j]
list2.pop(2)               # removes -55 → [25.5, True, (1+2j)]

my_list = [1,2,3,4,5]
my_list.clear()             # []

list1 = ["a","b","c","d"]
del list1[2]                 # ['a','b','d']

list2 = [25.5, True, -55, 1+2j]
del list2[0:2]               # [-55, (1+2j)]
```

👉 `remove()` → by **value**. `pop()`/`del` → by **index**. `clear()` → empties whole list.

Python Cheat Sheet: Looping Through List Items
1. Quick Summary & Cheat Table
Method	Best Used For	Code Snippet	Key Characteristic
`for` Loop	Standard iteration	`for x in lst:`	Simple, Pythonic, directly yields items.
`while` Loop	Custom stop conditions	`while i < len(lst):`	Requires manual index management & incrementing.
Index Range	Accessing/Modifying by position	`for i in range(len(lst)):`	Uses zero-based index to access items via `lst[i]`.
`enumerate()`	Tracking item + index together	`for i, item in enumerate(lst):`	Returns `(index, element)` tuples automatically.
List Comprehension	Creating new lists on the fly	`[expr for item in lst]`	Concise, inline, returns a modified list.
---
2. Detailed Syntax & Examples
Method A: Direct `for` Loop (Standard)
Iterates over elements directly without managing an index.
```python
lst = [25, 12, 10, -21]

for num in lst:
    print(num, end=' ')
# Output: 25 12 10 -21
```
---
Method B: `while` Loop (Manual Indexing)
Requires explicit index initialization (`i = 0`) and manual counter updates (`i += 1`).
```python
lst = [1, 2, 3, 4]
i = 0

while i < len(lst):
    print(lst[i])
    i += 1
# Output: 1 2 3 4
```
---
Method C: Loop with `range(len())` (Index-based)
Useful when the numeric position of elements is explicitly needed.
```python
lst = [25, 12, 10]

for i in range(len(lst)):
    print(f"lst[{i}]: {lst[i]}")
# Output:
# lst[0]: 25
# lst[1]: 12
# lst[2]: 10
```
---
Method D: `enumerate()` Function (Best Practice for Index + Value)
Combines position tracking with direct element access.
```python
fruits = ["apple", "banana", "cherry"]

for index, fruit in enumerate(fruits):
    print(index, fruit)
# Output:
# 0 apple
# 1 banana
# 2 cherry
```
---
Method E: List Comprehension (Concise Transformation)
Applies an operation to every element to generate a new list.
Syntax: `[expression for item in iterable]`
```python
numbers = [1, 2, 3, 4, 5]
squared = [num ** 2 for num in numbers]

print(squared)
# Output: [1, 4, 9, 16, 25]
```
---
3. Key Memory Hooks for Exams/Interviews
Pythonic Preference: Use `for item in list` by default. Use `enumerate()` instead of `range(len())` when you need both the index and value.
`while` Loop Risk: Forgetting `i += 1` results in an infinite loop.
Index Rules: Python indices are 0-indexed (start at 0 and run up to `len(list) - 1`).

# List Comprehension — Micro Notes

## Syntax
```python
new_list = [expression for item in iterable if condition]
```

## Basic Example
```python
string = "hello world"
upper = [c.upper() for c in string if c.isalpha()]
print(upper)   # ['H','E','L','L','O','W','O','R','L','D']
```

## With Lambda
```python
original_list = [1,2,3,4,5]
doubled = [(lambda x: x*2)(x) for x in original_list]
print(doubled)   # [2,4,6,8,10]
```

## Nested Loops (Combinations)
```python
list1=[1,2,3]; list2=[4,5,6]
comb = [(x,y) for x in list1 for y in list2]
print(comb)   # [(1,4),(1,5),(1,6),(2,4)...(3,6)]
```

## With Conditionals
```python
evens = [x for x in range(1,21) if x%2==0]
print(evens)   # [2,4,6,...,20]
```

## vs For Loop (Same Result)
```python
# For loop
chars=[]
for ch in 'TutorialsPoint':
    if ch not in 'aeiou':
        chars.append(ch)

# List comprehension
chars = [ch for ch in 'TutorialsPoint' if ch not in 'aeiou']
```

## Squares Example
```python
squares = [x*x for x in range(1,11)]
# [1,4,9,16,25,36,49,64,81,100]
```

## Advantages
- **Concise** — less code than for-loop
- **Efficient** — faster (interpreter-optimized)
- **Clear** — readable intent
- **Fewer bugs** — compact = less error-prone

## Quick Recall
`[expr for item in iterable if cond]` → replaces for-loop + append pattern in one line.

# Sorting Lists — Micro Notes

## Two Ways to Sort
| Method | Modifies Original? | Returns |
|---|---|---|
| `list.sort()` | Yes (in-place) | `None` |
| `sorted(iterable)` | No (leaves original unchanged) | New sorted list |

## `sort()` Method
```python
list_name.sort(key=None, reverse=False)
```
```python
list1 = ['physics','Biology','chemistry','maths']
list1.sort()
# ['Biology', 'chemistry', 'maths', 'physics']

list2 = [10,16,9,24,5]
list2.sort()
# [5, 9, 10, 16, 24]
```

## `sorted()` Function
```python
sorted(iterable, key=None, reverse=False)
```
```python
numbers = [3,1,4,1,5,9,2,6,5,3,5]
print(sorted(numbers, reverse=True))
# [9,6,5,5,5,4,3,3,2,1,1]
```

## Sorting with `key` (Callback Function)

**Using `str.lower`:**
```python
list1 = ['Physics','biology','Biomechanics','psychology']
list1.sort(key=str.lower)
# ['biology', 'Biomechanics', 'Physics', 'psychology']
```

**Using custom function:**
```python
def myfunction(x):
    return x % 10

list1 = [17,23,46,51,90]
list1.sort(key=myfunction)
# [90, 51, 23, 46, 17]   → sorted by last digit
```

## Quick Recall
- `sort()` → in-place, no return value, only works on lists.
- `sorted()` → returns new list, works on any iterable (list/tuple/string).
- `reverse=True` → descending order.
- `key=func` → custom sort logic (case-insensitive, by remainder, etc.).

# Copying Lists — Micro Notes

## Shallow Copy vs Deep Copy
| Type | What It Does | Nested Changes Affect Original? |
|---|---|---|
| Shallow Copy | Copies references to elements | Yes (if elements are mutable) |
| Deep Copy | Recursively copies all nested objects | No — fully independent |

### Shallow Copy Example
```python
import copy
original_list = [[1,2,3],[4,5,6],[7,8,9]]
shallow = copy.copy(original_list)
shallow[0][0] = 100
print(original_list)   # [[100,2,3],[4,5,6],[7,8,9]]  ← changed too!
```

### Deep Copy Example
```python
import copy
original_list = [[1,2,3],[4,5,6],[7,8,9]]
deep = copy.deepcopy(original_list)
deep[0][0] = 100
print(original_list)   # [[1,2,3],[4,5,6],[7,8,9]]  ← unaffected
```

## Ways to Copy a List (Flat Lists)

### 1. Slice Notation
```python
original_list = [1,2,3,4,5]
copied_list = original_list[1:4]
copied_list[0] = 100
# original unaffected → [1,2,3,4,5]
```

### 2. `list()` Function
```python
copied_list = list(original_list)
```

### 3. `copy()` Function (shallow copy)
```python
import copy
copied_list = copy.copy(original_list)
```

## Quick Recall
- **Shallow copy** → new outer list, but inner objects still shared (risky with nested lists).
- **Deep copy** → fully independent, safe for nested/mutable structures.
- For simple **flat lists** (no nesting), slice `[:]`, `list()`, and `copy()` all work fine as independent copies.
- Use `copy.deepcopy()` when the list contains **nested lists/dicts**.

# Join Lists — Micro Notes

| Method | Syntax | Modifies Original? |
|---|---|---|
| `+` operator | `L1 + L2` | No (new list) |
| List comprehension | `[i for l in [L1,L2] for i in l]` | No (new list) |
| `append()` (loop) | `list1.append(elem)` | Yes |
| `extend()` | `list1.extend(list2)` | Yes |

```python
L1 = [10,20]; L2 = ['a','b']
L1 + L2                       # [10,20,'a','b']

[i for l in [L1,L2] for i in l]   # same result

list1=[1,2]; list2=[3,4]
for e in list2: list1.append(e)   # [1,2,3,4]

list1=[1,2]; list1.extend([3,4])  # [1,2,3,4]
```

👉 `+` → new list. `extend()` → fastest in-place join.

# Python Tuples — Micro Notes

## What Is a Tuple?
- Ordered sequence in `()`, comma-separated.
- Can hold **mixed data types**.
- **Immutable** — cannot add/modify/remove items.

```python
tup1 = ("Rohan", "Physics", 21, 69.75)
empty = ()
single = (50,)   # comma needed for single-item tuple
```

## Accessing Values
```python
tup1 = ('physics','chemistry',1997,2000)
print(tup1[0])      # physics
print(tup1[1:5])    # slicing works like lists
```

## Updating — Not Allowed Directly
```python
tup1 = (12, 34.56)
tup2 = ('abc','xyz')
tup3 = tup1 + tup2   # create NEW tuple by concatenation
# (12, 34.56, 'abc', 'xyz')
```

## Deleting
- Can't delete single elements.
- Can delete **entire tuple** with `del`.
```python
tup = ('physics','chemistry')
del tup   # tup no longer exists
```

## Tuple Operations
| Expression | Result | Meaning |
|---|---|---|
| `(1,2,3)+(4,5,6)` | `(1,2,3,4,5,6)` | Concatenation |
| `('Hi!',)*4` | `('Hi!','Hi!','Hi!','Hi!')` | Repetition |
| `3 in (1,2,3)` | `True` | Membership |

## Indexing & Slicing (same as list/string)
```python
L = ('spam','Spam','SPAM!')
L[2]    # SPAM!
L[-2]   # Spam
L[1:]   # ('Spam','SPAM!')
```

## No Enclosing Delimiters (Implicit Tuple)
```python
x, y = 1, 2   # tuple packing without ()
print(x, y)   # 1 2
```

## Built-in Functions
| Function | Purpose |
|---|---|
| `len(tuple)` | Length |
| `max(tuple)` | Max value |
| `min(tuple)` | Min value |
| `tuple(seq)` | Convert list → tuple |

## Quick Recall
- Tuple = **immutable list**.
- Single-item tuple needs trailing comma: `(50,)`.
- `+` → concat (new tuple), `*` → repeat.
- `del` removes whole tuple, not individual items.
# Access Tuple Items — Micro Notes

## Indexing (starts at 0)
```python
tuple1 = ("Rohan","Physics",21,69.75)
tuple1[0]   # Rohan
```

## Negative Indexing (from end, -1 = last)
```python
tup1 = ("a","b","c","d")
tup1[-1]    # d
```

## Slicing `[start:stop]` (stop is exclusive)
```python
tup1 = ("a","b","c","d")
tup1[1:]     # ('b','c','d')
tup1[1:3]    # ('b','c')   → subtuple
tup1[:2]     # ('a','b')
tup1[:]      # entire tuple
```

## Slicing with Negative Index
```python
tup2 = (1,2,3,4,5)
tup2[2:-1]   # (3, 4)
```

## Quick Recall
| Syntax | Meaning |
|---|---|
| `t[i]` | Item at index `i` |
| `t[-i]` | Item from end |
| `t[a:b]` | Items from `a` to `b-1` |
| `t[a:]` | From `a` to end |
| `t[:b]` | From start to `b-1` |
| `t[:]` | Full copy of tuple |

👉 Same indexing/slicing rules as **lists and strings**.

# Updating Tuples — Micro Notes

## Key Idea
- Tuples are **immutable** → can't change directly.
- "Update" = create a **new** tuple.

## 1. Using `+` (Concatenation)
```python
T1 = (10,20,30,40)
T2 = ('one','two')
T1 = T1 + T2
# (10, 20, 30, 40, 'one', 'two')
```

## 2. Using Slicing (insert in middle)
```python
T1 = (37,14,95,40)
new = ('green','blue')
updated = T1[:2] + new + T1[2:]
# (37, 14, 'green', 'blue', 95, 40)
```

## 3. Using List Comprehension
```python
T1 = (10,20,30,40)
updated = tuple([x+100 for x in T1])
# (110, 120, 130, 140)
```

## 4. Using `append()` (via list conversion)
```python
T1 = (10,20,30,40)
list_T1 = list(T1)
list_T1.append(50)
updated = tuple(list_T1)
# (10, 20, 30, 40, 50)
```

## Quick Recall
| Method | Approach |
|---|---|
| `+` | Concatenate tuples → new tuple |
| Slicing | Combine slices + new elements |
| List comp | Convert→modify→convert back |
| `append()` | Convert to list→append→convert back |

👉 All methods work around immutability by building a **new tuple**.

# Unpack Tuple Items — Micro Notes

## Basic Unpacking
- Assign tuple items to variables (count must match).
```python
tup1 = (10,20,30)
x, y, z = tup1
# x=10 y=20 z=30
```

## ValueError if Count Mismatches
```python
tup1 = (10,20,30)
x, y = tup1        # ValueError: too many values to unpack
x, y, p, q = tup1  # ValueError: not enough values to unpack
```

## Unpacking with `*` (variable-length)
- `*var` collects **extra** items as a **list**.

**`*` on last variable:**
```python
tup1 = (10,20,30)
x, *y = tup1
# x=10  y=[20,30]
```

**`*` in the middle:**
```python
tup1 = (10,20,30,40,50,60)
x, *y, z = tup1
# x=10  y=[20,30,40,50]  z=60
```

**`*` on first variable:**
```python
tup1 = (10,20,30,40,50,60)
*x, y, z = tup1
# x=[10,20,30,40]  y=50  z=60
```

## Quick Recall
- Normal unpacking → variable count **must equal** tuple length.
- `*var` → absorbs remaining items into a **list**; only one `*` allowed per unpacking.
- Fixed variables (without `*`) always get single values; `*` variable gets the "leftover".

# Joining Tuples — Micro Notes

| Method | Syntax | Result Type |
|---|---|---|
| `+` operator | `T1 + T2` | tuple |
| List comprehension | `[i for t in [T1,T2] for i in t]` | **list** (not tuple) |
| `extend()` (via list) | convert→extend→convert back | tuple |
| `sum()` | `sum((T1,T2), ())` | tuple (works only if numeric-safe start) |
| `for` loop | `T1 += (item,)` | tuple |

```python
T1 = (10,20); T2 = ('a','b')

T1 + T2                          # (10,20,'a','b')

[i for t in [T1,T2] for i in t]  # [10,20,'a','b']  ← list, not tuple

L1=list(T1); L2=list(T2)
L1.extend(L2); tuple(L1)          # (10,20,'a','b')

sum((T1,T2), ())                  # (10,20,'a','b')

for t in T2: T1 += (t,)            # (10,20,'a','b')
```

👉 `+` is simplest. List comprehension gives a **list**, not tuple, unless wrapped with `tuple(...)`.


# Tuple Methods — Micro Notes

## Key Point
- Tuples are **immutable** → only 2 built-in methods (no add/remove methods).

| Method | Purpose |
|---|---|
| `tuple.count(obj)` | Count occurrences of `obj` |
| `tuple.index(obj)` | Index of **first** occurrence of `obj` |

## `index()` Method
```python
tup1 = (25, 12, 10, -21, 10, 100)
x = tup1.index(10)
print(x)   # 2   (first occurrence)
```
- Raises `ValueError` if item not found.

## `count()` Method
```python
tup1 = (10, 20, 45, 10, 30, 10, 55)
c = tup1.count(10)
print(c)   # 3
```
- Works with evaluated expressions too:
```python
tup1 = (10, 20/80, 0.25, 10/40, 30, 10, 55)  # → (10, 0.25, 0.25, 0.25, 30, 10, 55)
tup1.count(0.25)   # 3
```

## Exploring Methods
```python
print(dir((1,2)))          # lists all tuple attributes/methods
print(help((1,2).index))   # detailed docs for index()
```

## Quick Recall
- Only **2 methods**: `count()` and `index()` — no `append`, `remove`, `sort`, etc.
- `index()` → first match, error if absent.
- `count()` → occurrence count, works on numeric expressions too.


# Python Sets — Micro Notes

## What Is a Set?
- **Unordered**, collection of **unique** elements.
- **Mutable** — can add/remove items.
- Defined using `{}` or `set()`.

```python
my_set = {1,2,3,4,5}
my_set = set([1,2,3,4,5])
```

## Duplicates Auto-Removed
```python
my_set = {1,2,2,3,3,4,5,5}
# {1, 2, 3, 4, 5}
```
- Can hold mixed (immutable) types: `{1, 'hello', (1,2,3)}`

## Add / Remove
```python
my_set.add(4)        # adds element

my_set.remove(3)      # removes; KeyError if absent
my_set.discard(5)     # removes; NO error if absent
```

## Membership Test
```python
2 in my_set   # True/False
```

## Set Operations
| Operation | Method | Operator |
|---|---|---|
| Union | `union()` | `|` |
| Intersection | `intersection()` | `&` |
| Difference | `difference()` | `-` |
| Symmetric Diff | `symmetric_difference()` | `^` |

## Set Comprehension
```python
squared_set = {x**2 for x in range(1,6)}
# {1, 4, 9, 16, 25}

even_set = {x for x in range(1,11) if x%2==0}
# {2, 4, 6, 8, 10}

nested_set = {(x,y) for x in range(1,3) for y in range(1,3)}
# {(1,1),(1,2),(2,1),(2,2)}
```

## Frozen Set (Immutable Set)
```python
fs = frozenset([1,2,3])
fs.add(4)   # AttributeError — frozenset has no add()
```

## Quick Recall
- Set = unordered + unique + mutable.
- `add()`/`remove()`/`discard()` → modify set.
- `remove()` errors if missing, `discard()` doesn't.
- `frozenset()` → immutable version of set.
- Set comprehension: `{expr for item in iterable if cond}`.

# Access Set Items — Micro Notes

## Key Point
- Sets are **unordered**, **no index/key** → can't access via `set[i]`.
- Access only via **loop** or **comprehension**.

## Using `for` Loop
```python
langs = {"C","C++","Java","Python"}
for lang in langs:
    print(lang)
```

## Using List Comprehension
```python
my_set = {1,2,3,4,5}
accessed = [item for item in my_set]
# [1, 2, 3, 4, 5]
```

## Accessing Subsets
```python
import itertools
original_set = {1,2,3,4}

{1,2}.issubset(original_set)   # True

# All 2-element subsets
[set(s) for s in itertools.combinations(original_set, 2)]
# [{1,2},{1,3},{1,4},{2,3},{2,4},{3,4}]
```

## Checking if Item Exists (`in` / `not in`)
```python
langs = {"C","C++","Java","Python"}
"Java" in langs        # True
"SQL" not in langs     # True
```

## Quick Recall
- No indexing (`set[0]` → Error).
- Use `for` loop or list comprehension to access elements.
- `issubset()` → check subset relation.
- `in` / `not in` → fast membership testing.

# Add Set Items — Micro Notes

## `add()` — Add Single Element
```python
language = set()
language.add("C")
language.add("Python")
# {'C', 'Python'}
```
- No change if element already present.

## `update()` — Add Multiple Elements
```python
my_set = {1,2,3}
my_set.update([4])
# {1,2,3,4}

lang1 = {"C","Java"}
lang2 = {"PHP","C#"}
lang1.update(lang2)
# {'C','Java','PHP','C#'}

set1 = set("Hello")
set1.update("World")
# {'H','e','l','o','W','r','d'}
```
- Accepts list, tuple, set, or string as argument.

## Union Operator `|` / `union()`
```python
lang1 = {"C","C++"}
lang2 = {"PHP","C#"}

lang1.union(lang2)     # method form
lang1 | lang2           # operator form
# {'C','C++','PHP','C#'}
```
- Also works with sequences (auto-converted to set):
```python
lang1.union(["PHP","C#"])
```

## Set Comprehension
```python
numbers = [1,2,3,4,5]
squares_set = {n**2 for n in numbers}
# {1, 4, 9, 16, 25}
```

## Quick Recall
| Method | Adds | Argument |
|---|---|---|
| `add(x)` | Single item | Immutable obj |
| `update(x)` | Multiple items | Iterable (list/tuple/set/string) |
| `union()` / `\|` | Combines 2 sets | Set or sequence |
| `{expr for x in iter}` | Custom generated set | — |

👉 Sets can only hold **immutable (hashable)** elements.

# Remove Set Items — Micro Notes

## Basic Removal Methods
| Method | Removes | Error if Missing/Empty? |
|---|---|---|
| `remove(x)` | Specific item | Yes → `KeyError` |
| `discard(x)` | Specific item | No |
| `pop()` | Arbitrary item | Yes, if set empty |
| `clear()` | All items | No |

```python
s = {"Rohan","Physics",21,69.75}
s.remove("Physics")     # error if not found
s.discard("PHP")        # no error even if absent
s.pop()                  # removes random item
s.clear()                 # set()
```

## Remove Common Items (`difference_update`)
```python
s1={1,2,3,4,5}; s2={4,5,6,7,8}
s1.difference_update(s2)
# s1 → {1,2,3}   (removes items also in s2)
```

## Remove Items in Either Set (Symmetric Difference)
```python
set1={1,2,3,4}; set2={3,4,5,6}
set1 ^ set2                        # {1,2,5,6}
set1.symmetric_difference(set2)     # same, new set
set1.symmetric_difference_update(set2)  # modifies set1 in-place
```

## Keep Only Common Items (`intersection_update`)
```python
set1={1,2,3,4}; set2={3,4,5,6}
set1.intersection_update(set2)
# set1 → {3,4}
```

## `intersection()` — Non-destructive Version
```python
s1={1,2,3,4,5}; s2={4,5,6,7,8}
s3 = s1.intersection(s2)
# s3 → {4,5}   (s1, s2 unchanged)
```

## Quick Recall Table
| Goal | Method |
|---|---|
| Remove 1 item (error if missing) | `remove()` |
| Remove 1 item (no error) | `discard()` |
| Remove random item | `pop()` |
| Empty the set | `clear()` |
| Remove common items | `difference_update()` |
| Keep only common items | `intersection_update()` |
| Get common items (new set) | `intersection()` |
| Remove uncommon (keep either-only) | `symmetric_difference_update()` / `^` |


# Loop Through Set Items — Micro Notes

## Key Point
- Sets are **unordered** → items accessed in arbitrary order.

## 1. `for` Loop
```python
my_set = {25,12,10,-21,10,100}
for item in my_set:
    print(item)
```

## 2. `while` Loop (using iterator)
```python
my_set = {1,2,3,4,5}
it = iter(my_set)
while True:
    try:
        print(next(it))
    except StopIteration:
        break
```

## 3. Set Comprehension
```python
numbers = [1,2,3,4,5]
squares_evens = {x**2 for x in numbers if x%2==0}
# {4, 16}
```

## 4. Using `enumerate()` (convert to list first)
```python
my_set = {1,2,3,4,5}
for index, item in enumerate(list(my_set)):
    print(index, item)
```
- `enumerate()` needs a sequence → set converted to list first.

## Using `add()` While Looping (populate a set)
```python
my_set = set()
for i in range(5):
    my_set.add(i)
# {0,1,2,3,4}
```
- `add()` itself doesn't iterate — used *inside* a loop to build the set.

## Quick Recall
| Technique | Use Case |
|---|---|
| `for item in set` | Simplest, most common |
| `while` + `iter()`/`next()` | Manual iterator control |
| Set comprehension | Build filtered/transformed set |
| `enumerate(list(set))` | Need index + value |
| `add()` in loop | Populate set from another sequence |


# Python Dictionaries — Quick Notes

## What Is a Dictionary?
- Key-value pairs, `{key: value}`, unordered* (ordered since 3.7 insertion-wise), **mutable**, indexed by keys.
```python
marks = {"Savita":67, "Imtiaz":88}
```

## Key Features
| Feature | Meaning |
|---|---|
| Unordered→Ordered | 3.7+ maintains insertion order |
| Mutable | Can add/change/remove items |
| Indexed by key | Not by position |
| Unique keys | Duplicate key → last value wins |
| Heterogeneous | Keys/values can be any type (key must be immutable) |

## Valid/Invalid Keys
```python
d1 = {("a","b"):"tuple key"}   # OK — tuple is immutable
d1 = {["a","b"]:"x"}            # TypeError: unhashable type 'list'
```

## Creating a Dictionary
```python
d1 = {"Name":"Sachin", "Age":48}
d2 = dict(name="Alice", age=21)
```

## Accessing Items
```python
d2["name"]          # Alice
d2.get("age")        # 21 (safer — no error if missing)
```

## Modifying / Adding
```python
d2["age"] = 22              # modify
d2["year"] = 2023           # add new key
```

## Removing Items
```python
del d2["major"]
year = d2.pop("year")     # removes & returns value
d2.popitem()                 # removes last inserted pair
d2.clear()                    # empties dict
```

## Iterating
```python
for k in d2: print(k, d2[k])
for v in d2.values(): print(v)
for k,v in d2.items(): print(k, v)
```

## Dictionary Key Rules
- **No duplicate keys** — last assignment wins:
```python
d = {'Name':'Zara', 'Name':'Manni'}
d['Name']   # Manni
```
- **Keys must be immutable** (str, number, tuple) — list as key → `TypeError`.

## Dictionary Operators
| Operator | Meaning |
|---|---|
| `dict[key]` | Get/set value |
| `d1 \| d2` | Union → new merged dict |
| `d1 \|= d2` | Union → update `d1` in place |

## Common Methods
| Method | Purpose |
|---|---|
| `clear()` | Remove all items |
| `copy()` | Shallow copy |
| `fromkeys(seq, val)` | New dict from keys list |
| `get(key, default)` | Safe value fetch |
| `items()` | List of (key,value) pairs |
| `keys()` | List of keys |
| `values()` | List of values |
| `setdefault(key, default)` | Get value, or set default if missing |
| `update(dict2)` | Merge another dict in |

## Built-in Functions
| Function | Purpose |
|---|---|
| `len(dict)` | Number of items |
| `str(dict)` | String representation |
| `type(var)` | Check if it's a dict |

## Quick Recall
- `{}` or `dict()` → create.
- `[]` → direct access (error if missing); `.get()` → safe access.
- Keys: unique + immutable only.
- `items()/keys()/values()` → for iteration.
- `\|` → merge dicts (Python 3.9+).

# Change Dictionary Items — Quick Notes

## Modify a Value
```python
person = {'name':'Alice','age':25,'city':'New York'}
person['age'] = 26
```

## Update Multiple Values (`update()`)
```python
person.update({'age':26, 'city':'Los Angeles'})
```

## Conditional Modification
```python
if person['age'] == 25:
    person['age'] = 26
```

## Add New Key-Value Pair
```python
person['city'] = 'New York'          # direct assignment

person.setdefault('city', 'New York')  # only adds if key doesn't exist
```

## Remove Key-Value Pairs
| Method | Behavior |
|---|---|
| `del d[key]` | Removes key, no return |
| `d.pop(key)` | Removes key, **returns** value |
| `d.popitem()` | Removes **last** pair, returns as tuple |

```python
del person['age']
removed_age = person.pop('age')              # 25
removed_item = person.popitem()                # ('city','New York')
```

## Quick Recall
- `d[key] = val` → modify/add single value.
- `update()` → modify/add multiple at once.
- `setdefault()` → add only if key missing (won't overwrite existing).
- `del` → remove (no return), `pop()` → remove + return value, `popitem()` → remove + return last pair.

# Add Dictionary Items — Quick Notes

## Ways to Add Items
| Method | Syntax |
|---|---|
| Square brackets | `d[key] = val` |
| `update()` | `d.update({...})` |
| Unpacking | `{**d1, **d2}` |
| Union operator | `d1 \| d2` |
| In-place union | `d1 \|= d2` |
| `setdefault()` | `d.setdefault(key, default)` |
| `defaultdict()` | auto-creates missing keys |

## 1. Square Brackets
```python
marks = {"Savita":67}
marks['Kavya'] = 58
```
- Updates if key exists, adds if new.

## 2. `update()` — Add/Merge Multiple
```python
marks.update({'Kavya':58, 'Mohan':98})
```

## 3. Unpacking (`**`)
```python
marks = {"Savita":67, "Laxman":91}
marks1 = {"Laxman":89, "Sharad":51}
newmarks = {**marks, **marks1}
# Laxman → 89 (marks1 overwrites on conflict)
```

## 4. Union Operator `|` (new dict, Python 3.9+)
```python
newmarks = marks | marks1    # right-side values win on conflict
```

## 5. `|=` Operator (in-place merge)
```python
marks |= marks1    # updates marks directly
```

## 6. `setdefault()` — Add Only If Missing
```python
student = {"name":"Alice"}
student.setdefault("major", "Computer Science")
# adds 'major' only if not already present
```

## 7. `collections.defaultdict()` — Auto-Default Missing Keys
```python
from collections import defaultdict

d = defaultdict(int)
d["a"] += 1          # auto-inits to 0, then +1 → {'a':1}

d = defaultdict(list)
d["b"].append(1)     # auto-inits to [], then appends → {'b':[1]}

def default_value(): return "N/A"
d = defaultdict(default_value)
print(d["c"])          # N/A (auto-created)
```

## Quick Recall
- `[]` → simplest, add/update single key.
- `update()` / `**unpack` / `|` / `|=` → merge multiple pairs (later value wins on conflict).
- `setdefault()` → safe add, won't overwrite existing key.
- `defaultdict()` → auto-fills missing keys with a default factory (int, list, custom func).

# Remove Dictionary Items — Quick Notes

## Methods Overview
| Method | Removes | Returns | Error if Missing? |
|---|---|---|---|
| `del d[key]` | Specific key | Nothing | Yes (KeyError) |
| `del d` | Entire dict object | Nothing | — |
| `pop(key)` | Specific key | Value | Yes (unless default given) |
| `popitem()` | Last inserted pair | (key,value) tuple | Yes, if empty |
| `clear()` | All items | Nothing | No |

## 1. `del` Keyword
```python
numbers = {10:"Ten", 20:"Twenty", 30:"Thirty"}
del numbers[20]        # removes key 20
# {10:'Ten', 30:'Thirty'}

del numbers             # deletes entire dict object
# numbers no longer exists → NameError if accessed
```

## 2. `pop()` Method
```python
numbers = {10:"Ten", 20:"Twenty", 30:"Thirty"}
val = numbers.pop(20)
# val = 'Twenty', numbers = {10:'Ten', 30:'Thirty'}
```
- `pop(key, default)` → avoids KeyError if key missing.

## 3. `popitem()` Method
```python
numbers = {10:"Ten", 20:"Twenty", 30:"Thirty", 40:"Forty"}
val = numbers.popitem()
# val = (40, 'Forty')   → removes LAST inserted pair (3.7+)
```

## 4. `clear()` Method
```python
numbers.clear()
# {}
```

## 5. Dictionary Comprehension — NOT for Removal
- Comprehension **creates** new dicts (filter/transform), doesn't directly "remove" from original.
- To remove conditionally, loop with `pop()`:
```python
student_info = {"name":"Alice","age":21,"major":"CS"}
keys_to_remove = ["age","major"]
for key in keys_to_remove:
    student_info.pop(key, None)   # None avoids error if key missing
# {'name': 'Alice'}
```

## Quick Recall
- `del d[key]` → remove by key, no return.
- `pop(key)` → remove + return value (safe with default).
- `popitem()` → remove + return last pair (LIFO order since 3.7).
- `clear()` → empty the whole dict.
- Comprehension ≠ removal tool — use loop + `pop()` for conditional removal.

# Dictionary View Objects — Quick Notes

## Key Idea
- `items()`, `keys()`, `values()` return **view objects** — not static lists.
- Views are **dynamically updated** when the dictionary changes.

## 1. `items()` — (key, value) pairs
```python
numbers = {10:"Ten", 20:"Twenty"}
obj = numbers.items()
print(type(obj))   # <class 'dict_items'>
print(obj)          # dict_items([(10,'Ten'),(20,'Twenty')])

numbers.update({50:"Fifty"})
print(obj)           # auto-updated → dict_items([(10,'Ten'),(20,'Twenty'),(50,'Fifty')])
```

## 2. `keys()` — all keys
```python
obj = numbers.keys()
print(type(obj))   # <class 'dict_keys'>
print(obj)          # dict_keys([10, 20, 50])
```

## 3. `values()` — all values
```python
obj = numbers.values()
print(type(obj))   # <class 'dict_values'>
print(obj)          # dict_values(['Ten','Twenty','Fifty'])
```

## Quick Recall
| Method | Returns Type | Content |
|---|---|---|
| `items()` | `dict_items` | List of (key, value) tuples |
| `keys()` | `dict_keys` | List of keys |
| `values()` | `dict_values` | List of values |

👉 All three are **live views** — any update to the dictionary (add/remove/change) is **automatically reflected** in the view object without needing to call the method again.

# Loop Through Dictionaries — Quick Notes

## 4 Ways to Loop

### 1. Basic `for` Loop (over keys)
```python
student = {"name":"Alice","age":21}
for key in student:
    print(key, student[key])
```

### 2. `for` Loop with `items()` (key + value together)
```python
for key, value in student.items():
    print(key, value)
```

### 3. Using `keys()`
```python
for key in student.keys():
    print(key)              # just the key
    # or student[key] for the value
```

### 4. Using `values()`
```python
for value in student.values():
    print(value)             # just the value
```

## Quick Recall
| Method | Gives |
|---|---|
| `for key in d` | Keys only (default) |
| `d.items()` | (key, value) pairs together |
| `d.keys()` | Keys only (explicit) |
| `d.values()` | Values only |

👉 `.items()` is most common when you need **both** key and value.

# Copy Dictionaries — Quick Notes

## Key Idea
- `=` does **NOT** copy — just creates another reference to same dict.
- Use `copy()`, `dict()`, or `copy.deepcopy()` to actually copy.

## Shallow Copy
- New dict object, but **nested mutable objects** (lists/dicts inside) are still **shared references**.

### Using `copy()` Method
```python
original = {"name":"Alice","age":25,"skills":["Python"]}
shallow = original.copy()

shallow["age"] = 26                 # doesn't affect original
shallow["skills"].append("ML")       # DOES affect original (shared list!)
```

### Using `dict()` Function
```python
shallow = dict(original)   # same shallow-copy behavior as .copy()
```

## Deep Copy
- Recursively copies **everything**, including nested lists/dicts.
- Fully independent — changes in copy never affect original.

```python
import copy

original = {
    "name":"Alice", "age":25,
    "skills":["Python"],
    "education":{"degree":"Bachelor's"}
}
deep = copy.deepcopy(original)

deep["age"] = 26
deep["skills"].append("ML")
deep["education"]["degree"] = "Master's"
# original completely unaffected
```

## Quick Recall
| Method | Nested objects shared? | Use when |
|---|---|---|
| `=` (assignment) | Same object entirely | Never for copying |
| `.copy()` / `dict()` | Yes (shallow) | Flat dict, no nested mutables |
| `copy.deepcopy()` | No (fully independent) | Dict has nested lists/dicts |

👉 Shallow copy = safe for top-level keys, **risky** for nested mutable values.
👉 Deep copy = always safe, but slightly more overhead.

# Nested Dictionaries — Quick Notes

## What Is It?
- A dictionary where **values are themselves dictionaries** → hierarchical structure.

## Creating

**Direct assignment:**
```python
nested = {
    "outer1": {"inner1":"val1","inner2":"val2"},
    "outer2": {"inner3":"val3"}
}
```

**Using a loop:**
```python
nested = {}
for key in ["outer1","outer2"]:
    nested[key] = {"inner1":"val1"}
```

## Adding Items
```python
students = {"Alice":{"age":21}, "Bob":{"age":20}}

students["Alice"]["GPA"] = 3.8          # add key to existing nested dict
students["Charlie"] = {"age":22}         # add entirely new nested dict
```

## Accessing Items

**Direct indexing:**
```python
students["Alice"]["age"]   # 21
```

**Using `get()` (safer, avoids KeyError):**
```python
students.get("Alice", {}).get("major", "Not Found")
students.get("Dave", {}).get("major", "Not Found")   # 'Not Found' if missing
```

## Deleting
```python
del students["Bob"]   # removes Bob's entire nested dict
```

## Iterating (Nested Loop)
```python
for student, details in students.items():
    print(f"Student: {student}")
    for key, value in details.items():
        print(f"  {key}: {value}")
```

## Quick Recall
- Nested dict = dict inside a dict.
- Access via chained `[]`: `d[outer_key][inner_key]`.
- `.get().get()` → safe chained access with defaults.
- `del d[key]` → removes whole nested entry.
- Iterate with **nested `for` loops** (outer + inner `.items()`).

# Python Arrays — Quick Notes

## Key Idea
- Python has **no built-in array type** (unlike C++/Java).
- Lists are commonly used instead, but lists allow **mixed types**.
- True arrays (same-type elements) → use the `array` module.

## What Is an Array?
- Fixed-type container, elements stored at **contiguous memory**.
- Index starts at **0**; indices used to access elements.

## Creating an Array
```python
import array as arr

obj = arr.array(typecode, initializer)
```
- `typecode` → specifies data type of elements.
- `initializer` → optional list/iterable to fill array.

### Examples
```python
a = arr.array('i', [1,2,3])        # integer array
a = arr.array('u', 'BAT')            # unicode char array
a = arr.array('d', [1.1,2.2,3.3])    # float array
```

## Typecode Table (Important Ones)
| Typecode | Data Type | Byte Size |
|---|---|---|
| `'b'` | signed int | 1 |
| `'B'` | unsigned int | 1 |
| `'u'` | Unicode char | 2 |
| `'i'` | signed int | 2 |
| `'I'` | unsigned int | 2 |
| `'l'` | signed int | 4 |
| `'L'` | unsigned int | 4 |
| `'f'` | float | 4 |
| `'d'` | float | 8 |

## Basic Array Operations
| Operation | Meaning |
|---|---|
| Traverse | Print all elements |
| Insertion | Add element at given index |
| Deletion | Remove element at given index |
| Search | Find element by index or value |
| Update | Modify element at given index |

## Quick Recall
- `array` module → needed for true (same-type) arrays.
- List ≠ array (list allows mixed types, array doesn't).
- Typecode decides the data type stored (`'i'`=int, `'d'`=float, `'u'`=char).
- Basic ops: Traverse, Insert, Delete, Search, Update.

