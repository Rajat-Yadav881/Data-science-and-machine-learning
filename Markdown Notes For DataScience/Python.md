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

