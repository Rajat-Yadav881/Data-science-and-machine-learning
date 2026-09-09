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

| Operator(s) | Description | Associativity |
|---|---|---|
| `**` | Exponent | **Right to Left** |
| `%  *  /  //` | Modulus, Multiplication, Division, Floor Division | **Left to Right** |
| `+  -` | Addition, Subtraction | **Left to Right** |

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
- [ ] Shorter sequence that's a prefix of the longer one is considered smaller
- [ ] Dictionaries: `<` / `>` not supported; equality is checked via `==` / `!=`