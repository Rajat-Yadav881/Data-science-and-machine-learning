# Python OOP — Running Notes

> This file will keep growing as more topics are added.

---

## 1. OOP Overview

- **OOP** = Object-Oriented Programming → uses **objects** (real-world entities with state + behavior).
- Python fully supports OOP (classes & objects).

### Procedural vs OOP
- **Procedural approach** (older, 50s-60s): program = series of instructions → broken into **functions**.
- Problems with procedural approach:
  - Top-down → hard to maintain
  - Too much **global data** → memory overhead
  - Data treated as less important than process
  - No restriction on how data moves across functions

### Objects = Attributes + Behavior
| Concept | Meaning | Example (Student) |
|---|---|---|
| Attribute | Data/property | name, class, marks |
| Behavior | Function/action | compute percentage |

- **Class** = blueprint defining attributes + behavior.
- **Object** = instance of a class.

---

## 2. Core OOP Principles
1. **Class**
2. **Object**
3. **Encapsulation**
4. **Inheritance**
5. **Polymorphism**

---

## 3. Class & Object

```python
class Smartphone:
    def __init__(self, device, brand):
        self.device = device
        self.brand = brand

    def description(self):
        return f"{self.device} of {self.brand} supports Android 14"

phoneObj = Smartphone("Smartphone", "Samsung")
print(phoneObj.description())
# Smartphone of Samsung supports Android 14
```
- `__init__` → constructor, runs automatically on object creation.
- `self` → refers to the current object.
- Access members via **dot notation**: `obj.attribute`, `obj.method()`.

---

## 4. Encapsulation
- Restricting direct access to data — data hidden, accessed via methods.
- `__variable` (double underscore prefix) → "private" (name-mangled).

```python
class Desktop:
    def __init__(self):
        self.__max_price = 25000

    def sell(self):
        return f"Selling Price: {self.__max_price}"

    def set_max_price(self, price):
        if price > self.__max_price:
            self.__max_price = price

d = Desktop()
print(d.sell())              # 25000
d.__max_price = 35000        # doesn't actually change private var
print(d.sell())              # still 25000
d.set_max_price(35000)       # correct way — via setter
print(d.sell())              # 35000
```
👉 Direct external assignment to `__max_price` fails silently — only the setter method can modify it (true encapsulation).

---

## 5. Inheritance
- Child class reuses parent class's attributes/methods.
- Syntax: `class Child(Parent):`

```python
class Parent:
    parentAttr = 100
    def __init__(self):
        print("Calling parent constructor")
    def parentMethod(self):
        print("Calling parent method")
    def setAttr(self, attr):
        Parent.parentAttr = attr
    def getAttr(self):
        print("Parent attribute :", Parent.parentAttr)

class Child(Parent):
    def __init__(self):
        print("Calling child constructor")
    def childMethod(self):
        print("Calling child method")

c = Child()
c.childMethod()     # own method
c.parentMethod()    # inherited method
c.setAttr(200)
c.getAttr()          # Parent attribute : 200
```

**Multiple Inheritance:**
```python
class A: ...
class B: ...
class C(A, B): ...   # inherits from both A and B
```

**Checking relationships:**
| Function | Checks |
|---|---|
| `issubclass(sub, sup)` | Is `sub` a subclass of `sup`? |
| `isinstance(obj, Class)` | Is `obj` an instance of `Class` (or its subclass)? |

---

## 6. Polymorphism
- "Many forms" → subclass provides its own implementation of a method already in the parent (**method overriding**).

```python
class Parent:
    def myMethod(self):
        print("Calling parent method")

class Child(Parent):
    def myMethod(self):
        print("Calling child method")   # overrides parent

c = Child()
c.myMethod()   # Calling child method
```

---

## 7. Dunder (Magic) Methods — Overloading

| Method | Purpose | Sample Call |
|---|---|---|
| `__init__(self,...)` | Constructor | `obj = ClassName(args)` |
| `__del__(self)` | Destructor | `del obj` |
| `__repr__(self)` | Evaluable string repr | `repr(obj)` |
| `__str__(self)` | Printable string repr | `str(obj)` |
| `__cmp__(self, x)` | Comparison | `cmp(obj, x)` |

### Operator Overloading (e.g., `+`)
```python
class Vector:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __str__(self):
        return 'Vector (%d, %d)' % (self.a, self.b)
    def __add__(self, other):
        return Vector(self.a + other.a, self.b + other.b)

v1 = Vector(2,10)
v2 = Vector(5,-2)
print(v1 + v2)   # Vector (7, 8)
```
👉 Define `__add__` to make `+` work with custom objects.

---

## Quick Recall (So Far)
- Class = blueprint, Object = instance.
- `__init__` → constructor, `self` → current instance.
- Encapsulation → `__var` hides data, access via methods.
- Inheritance → `class Child(Parent)`, reuse + extend.
- Polymorphism → override parent methods in child.
- Dunder methods (`__str__`, `__add__`, etc.) → customize built-in behavior.

---
*(More topics to be added below as shared...)*


# Python OOP — Running Notes

> This file will keep growing as more topics are added.

---

## 1. OOP Overview

- **OOP** = Object-Oriented Programming → uses **objects** (real-world entities with state + behavior).
- Python fully supports OOP (classes & objects).

### Procedural vs OOP
- **Procedural approach** (older, 50s-60s): program = series of instructions → broken into **functions**.
- Problems with procedural approach:
  - Top-down → hard to maintain
  - Too much **global data** → memory overhead
  - Data treated as less important than process
  - No restriction on how data moves across functions

### Objects = Attributes + Behavior
| Concept | Meaning | Example (Student) |
|---|---|---|
| Attribute | Data/property | name, class, marks |
| Behavior | Function/action | compute percentage |

- **Class** = blueprint defining attributes + behavior.
- **Object** = instance of a class.

---

## 2. Core OOP Principles
1. **Class**
2. **Object**
3. **Encapsulation**
4. **Inheritance**
5. **Polymorphism**

---

## 3. Class & Object

```python
class Smartphone:
    def __init__(self, device, brand):
        self.device = device
        self.brand = brand

    def description(self):
        return f"{self.device} of {self.brand} supports Android 14"

phoneObj = Smartphone("Smartphone", "Samsung")
print(phoneObj.description())
# Smartphone of Samsung supports Android 14
```
- `__init__` → constructor, runs automatically on object creation.
- `self` → refers to the current object.
- Access members via **dot notation**: `obj.attribute`, `obj.method()`.

---

## 4. Encapsulation
- Restricting direct access to data — data hidden, accessed via methods.
- `__variable` (double underscore prefix) → "private" (name-mangled).

```python
class Desktop:
    def __init__(self):
        self.__max_price = 25000

    def sell(self):
        return f"Selling Price: {self.__max_price}"

    def set_max_price(self, price):
        if price > self.__max_price:
            self.__max_price = price

d = Desktop()
print(d.sell())              # 25000
d.__max_price = 35000        # doesn't actually change private var
print(d.sell())              # still 25000
d.set_max_price(35000)       # correct way — via setter
print(d.sell())              # 35000
```
👉 Direct external assignment to `__max_price` fails silently — only the setter method can modify it (true encapsulation).

---

## 5. Inheritance
- Child class reuses parent class's attributes/methods.
- Syntax: `class Child(Parent):`

```python
class Parent:
    parentAttr = 100
    def __init__(self):
        print("Calling parent constructor")
    def parentMethod(self):
        print("Calling parent method")
    def setAttr(self, attr):
        Parent.parentAttr = attr
    def getAttr(self):
        print("Parent attribute :", Parent.parentAttr)

class Child(Parent):
    def __init__(self):
        print("Calling child constructor")
    def childMethod(self):
        print("Calling child method")

c = Child()
c.childMethod()     # own method
c.parentMethod()    # inherited method
c.setAttr(200)
c.getAttr()          # Parent attribute : 200
```

**Multiple Inheritance:**
```python
class A: ...
class B: ...
class C(A, B): ...   # inherits from both A and B
```

**Checking relationships:**
| Function | Checks |
|---|---|
| `issubclass(sub, sup)` | Is `sub` a subclass of `sup`? |
| `isinstance(obj, Class)` | Is `obj` an instance of `Class` (or its subclass)? |

---

## 6. Polymorphism
- "Many forms" → subclass provides its own implementation of a method already in the parent (**method overriding**).

```python
class Parent:
    def myMethod(self):
        print("Calling parent method")

class Child(Parent):
    def myMethod(self):
        print("Calling child method")   # overrides parent

c = Child()
c.myMethod()   # Calling child method
```

---

## 7. Dunder (Magic) Methods — Overloading

| Method | Purpose | Sample Call |
|---|---|---|
| `__init__(self,...)` | Constructor | `obj = ClassName(args)` |
| `__del__(self)` | Destructor | `del obj` |
| `__repr__(self)` | Evaluable string repr | `repr(obj)` |
| `__str__(self)` | Printable string repr | `str(obj)` |
| `__cmp__(self, x)` | Comparison | `cmp(obj, x)` |

### Operator Overloading (e.g., `+`)
```python
class Vector:
    def __init__(self, a, b):
        self.a = a
        self.b = b
    def __str__(self):
        return 'Vector (%d, %d)' % (self.a, self.b)
    def __add__(self, other):
        return Vector(self.a + other.a, self.b + other.b)

v1 = Vector(2,10)
v2 = Vector(5,-2)
print(v1 + v2)   # Vector (7, 8)
```
👉 Define `__add__` to make `+` work with custom objects.

---

## Quick Recall (So Far)
- Class = blueprint, Object = instance.
- `__init__` → constructor, `self` → current instance.
- Encapsulation → `__var` hides data, access via methods.
- Inheritance → `class Child(Parent)`, reuse + extend.
- Polymorphism → override parent methods in child.
- Dunder methods (`__str__`, `__add__`, etc.) → customize built-in behavior.

---

## 8. Class & Object — Deeper Look

- Everything in Python is an **object** (numbers, strings, lists, functions, etc.) of some built-in or user-defined class.
- `object` class is the **base class** for all classes in Python.

### Creating a Class
```python
class ClassName:
    'Optional docstring'
    class_suite   # attributes + methods
```

```python
class Employee:
    'Common base class for all employees'
    empCount = 0          # class variable (shared by all instances)

    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        Employee.empCount += 1

    def displayCount(self):
        print("Total Employee %d" % Employee.empCount)

    def displayEmployee(self):
        print("Name:", self.name, ", Salary:", self.salary)
```
- `empCount` → class variable, shared across all objects.
- `self` → auto-passed reference to current instance (not passed manually while calling).

### Creating Objects
```python
emp1 = Employee("Zara", 2000)
emp2 = Employee("Manni", 5000)
```

### Accessing Attributes
```python
emp1.displayEmployee()
print(Employee.empCount)      # class variable via class name
```

### Add / Modify / Delete Attributes Dynamically
```python
emp1.age = 7        # add
emp1.age = 8        # modify
del emp1.age         # delete
```

### Attribute Functions (alternative to dot notation)
| Function | Purpose |
|---|---|
| `getattr(obj, name)` | Get attribute value |
| `hasattr(obj, name)` | Check if attribute exists |
| `setattr(obj, name, value)` | Set/create attribute |
| `delattr(obj, name)` | Delete attribute |

```python
hasattr(emp1, 'age')
getattr(emp1, 'age')
setattr(emp1, 'age', 8)
delattr(emp1, 'age')
```

---

## 9. Built-in Class Attributes

| Attribute | Meaning |
|---|---|
| `__dict__` | Class namespace dictionary |
| `__doc__` | Docstring |
| `__name__` | Class name |
| `__module__` | Module where class is defined |
| `__bases__` | Tuple of base (parent) classes |

```python
print(Employee.__doc__)
print(Employee.__name__)
print(Employee.__bases__)
```

---

## 10. Built-in Class of Data Types
- Use `type()` to check which built-in class a value belongs to.
```python
type(20)          # <class 'int'>
type(55.50)        # <class 'float'>
type("Hi")          # <class 'str'>
type({'a':1})        # <class 'dict'>
type(len)              # <class 'builtin_function_or_method'>
```

---

## 11. Garbage Collection (Destroying Objects)
- Python **auto-deletes** unused objects to free memory.
- Triggered when an object's **reference count reaches 0**.
- Ref count ↑ → new name assigned / added to a container.
- Ref count ↓ → `del`, reassignment, or going out of scope.

### `__del__()` — Destructor
- Special method called just before an object is destroyed.
```python
class Point:
    def __init__(self, x=0, y=0):
        self.x = x
        self.y = y
    def __del__(self):
        print(self.__class__.__name__, "destroyed")

pt1 = Point()
pt2 = pt1
pt3 = pt1
del pt1
del pt2
del pt3        # only now → "Point destroyed" (ref count hits 0)
```

---

## 12. Data Hiding (Name Mangling)
- Prefix attribute with `__` (double underscore) → hidden from outside.
- Python internally renames it to `_ClassName__attrName`.

```python
class JustCounter:
    __secretCount = 0
    def count(self):
        self.__secretCount += 1
        print(self.__secretCount)

c = JustCounter()
c.count()          # 1
c.count()          # 2
print(c.__secretCount)          # AttributeError!
print(c._JustCounter__secretCount)   # 2  ← works (name-mangled access)
```

---

## Quick Recall (Updated)
- `object` → base class of everything in Python.
- Class variable (shared) vs instance variable (`self.x`, unique per object).
- `getattr/hasattr/setattr/delattr` → dynamic attribute handling.
- `__dict__`, `__doc__`, `__name__`, `__module__`, `__bases__` → built-in class info.
- `type()` → check an object's class.
- Garbage collection → auto, based on reference count; `__del__()` = destructor.
- `__var` → name-mangled to `_ClassName__var` for data hiding.

---
*(More topics to be added below as shared...)*

# Python Class Attributes & Instance Attributes – Quick Revision Notes

### What are Attributes?
Variables defined inside a class.  
They describe the data a class holds.

**Two types:**
1. **Class Attributes**
2. **Instance Attributes**

---

### Class Attributes
- Belong to the **class** (not individual objects)
- **Shared** by all instances
- Defined **outside** any method (including `__init__`)
- Can be accessed using both **class name** and **object name**

**Example**
```python
class Employee:
    name = "Bhavesh Aggarwal"   # class attribute
    age = 30

emp = Employee()
print(emp.name)          # via object
print(Employee.name)     # via class
```

**Modifying Class Attribute**
```python
class Employee:
    empCount = 0          # class attribute

    def __init__(self, name, age):
        self.name = name
        self.age = age
        Employee.empCount += 1   # modify using class name

e1 = Employee("Bhavana", 24)   # empCount = 1
e2 = Employee("Rajesh", 26)    # empCount = 2
```

**Why use Class Attributes?**
- Same value for every object
- Set default values
- Useful for counters / shared data
- Help create singletons

---

### Built-in Class Attributes
Every class has these:

| Attribute    | Meaning                          |
|--------------|----------------------------------|
| `__dict__`   | Class namespace (dictionary)     |
| `__doc__`    | Documentation string             |
| `__name__`   | Class name                       |
| `__module__` | Module where class is defined    |
| `__bases__`  | Base classes (tuple)             |

Access: `ClassName.__name__`, `ClassName.__dict__`, etc.

---

### Instance Attributes
- Belong to **individual objects**
- Defined **inside `__init__`** using `self`
- Unique to each instance
- Accessed only via the object

**Example**
```python
class Student:
    def __init__(self, name, grade):
        self.name = name      # instance attribute
        self.grade = grade

s1 = Student("Ram", "B")
s2 = Student("Shyam", "C")
```

---

### Instance vs Class Attributes (Quick Comparison)

| Point           | Instance Attribute             | Class Attribute                 |
|-----------------|--------------------------------|---------------------------------|
| Defined where   | Inside `__init__`              | Outside any method              |
| Access          | Only via object                | Via class **or** object         |
| Value           | Unique to each object          | Shared by all objects           |
| Change effect   | Affects only that object       | Affects all objects             |

---

**Remember**
- Class attribute → shared, defined at class level  
- Instance attribute → unique, defined with `self` in `__init__`

# Python OOP — Running Notes (Short)

## 1. OOP Basics
- OOP = objects (attributes + behavior). Class = blueprint, Object = instance.
- Procedural (old) had global data, top-down, hard to maintain → OOP fixes this.
- 5 pillars: Class, Object, Encapsulation, Inheritance, Polymorphism.

## 2. Class & Object
```python
class Smartphone:
    def __init__(self, device, brand):
        self.device = device
        self.brand = brand
    def description(self):
        return f"{self.device} of {self.brand}"

obj = Smartphone("Phone", "Samsung")
```
- `__init__` = constructor. `self` = current instance. Access via `obj.attr` / `obj.method()`.
- `object` class is base of all Python classes.
- `type(x)` → tells built-in class of any value.

## 3. Encapsulation
- `__var` (double underscore) → hides data, name-mangled to `_ClassName__var`.
- Access/modify only via class methods (getter/setter), not directly from outside.

## 4. Inheritance
```python
class Parent:
    def parentMethod(self): print("parent")

class Child(Parent):
    def childMethod(self): print("child")

c = Child()
c.parentMethod()   # inherited
```
- Multiple inheritance: `class C(A, B):`
- `issubclass(sub, sup)`, `isinstance(obj, Class)` → check relationships.

## 5. Polymorphism
- Child overrides parent's method (same name, new behavior).

## 6. Dunder (Magic) Methods
| Method | Purpose |
|---|---|
| `__init__` | Constructor |
| `__del__` | Destructor |
| `__str__` | `str(obj)` representation |
| `__repr__` | `repr(obj)` representation |
| `__add__` | Operator overloading (`+`) |

```python
class Vector:
    def __init__(self,a,b): self.a=a; self.b=b
    def __add__(self,o): return Vector(self.a+o.a, self.b+o.b)
```

## 7. Attributes: Class vs Instance
| | Instance Attr | Class Attr |
|---|---|---|
| Defined | Inside `__init__` (`self.x`) | Inside class, outside `__init__` |
| Access | Via object only | Via class or object |
| Shared? | No | Yes (all objects) |

```python
class Employee:
    empCount = 0            # class attr
    def __init__(self, name):
        self.name = name    # instance attr
        Employee.empCount += 1
```
- Modify class attr via `ClassName.attr = val` (not `self.attr =`, that creates instance attr instead).

## 8. Dynamic Attribute Handling
| Function | Purpose |
|---|---|
| `getattr(obj,name)` | Get value |
| `hasattr(obj,name)` | Check exists |
| `setattr(obj,name,val)` | Set/create |
| `delattr(obj,name)` | Delete |

## 9. Built-in Class Attributes
`__dict__`, `__doc__`, `__name__`, `__module__`, `__bases__` — accessed via `ClassName.__xxx__`.

## 10. Garbage Collection
- Auto-deletes objects when **reference count = 0**.
- `__del__(self)` → destructor, runs just before object is destroyed.

## 11. Class Methods
- `cls` ↔ `self` (class method ↔ instance method).
```python
class Employee:
    empCount = 0
    def __init__(self, name):
        self.name = name
        Employee.empCount += 1

    @classmethod
    def showcount(cls):
        print(cls.empCount)

    @classmethod
    def newemployee(cls, name):   # alternate constructor
        return cls(name)
```
- Also: `classmethod(func)` (older way) same as `@classmethod`.
- Dynamically add/remove: `setattr(Cls, "name", classmethod_func)` / `del Cls.method`.
- Static method: like class method but **no `cls`**, can't touch class state.

## Quick Recall
- `self` → instance, `cls` → class.
- `__var` → private (name-mangled).
- Class attr shared; instance attr unique.
- `__init__`/`__del__` → constructor/destructor.
- `@classmethod` → alt constructors, class-level operations.

---
*(More topics to be added as shared...)*

# Python Static Method – Quick Revision Notes

## What it is
- A method that belongs to the **class**, not an instance
- No `self` or `cls` required
- Can't access/modify instance or class state directly

## Why "static"?
Bound to the class, behaves same regardless of object state — used for utility/helper functions related to the class.

## Two ways to create

### 1. `staticmethod()` function
```python
def show():
    print("hello")
show = staticmethod(show)
```

### 2. `@staticmethod` decorator (preferred, modern way)
```python
@staticmethod
def show():
    print("hello")
```

## Calling it
- Via class: `ClassName.method()`
- Via object: `obj.method()` — both work

## Key differences (memory hook — "SIC" rule)

| Type | First arg | Access |
|---|---|---|
| **S**tatic method | none | neither instance nor class |
| **I**nstance method | `self` | instance data |
| **C**lass method | `cls` | class data |

## Advantages (memorize as U-I-P-P)
- **U**tility function — reusable, no instance needed
- **I**ndependent of instance — call via class name directly
- **P**redictable — behavior never changes with object state
- **P**revents overriding of that method's behavior

## One-line summary to recall instantly
> Static method = plain function stored inside a class, called without `self`/`cls`, used for class-level utility tasks.

# Python Constructors – Quick Revision Notes

## What it is
- A **constructor** is an instance method, automatically called when a new object is created
- Purpose: initialize instance variables as soon as the object is declared
- Python's constructor method is always named `__init__()`

## Syntax
```python
def __init__(self, parameters):
    # initialize instance variables
```
- `self` (reference to object) is a **mandatory** first parameter — name is convention, not a rule

## Types of Constructor

### 1. Default Constructor
No parameters other than `self`.
```python
class Employee:
    def __init__(self):
        self.name = "Bhavana"
        self.age = 24
```
- Every object gets the **same** values.

### 2. Parameterized Constructor
Takes extra parameters besides `self`.
```python
class Employee:
    def __init__(self, name, age):
        self.name = name
        self.age = age

e1 = Employee("Bhavana", 24)
e2 = Employee("Bharat", 25)
```
- Each object gets **different** values.
- Can add **default values** to params → object can be created with or without arguments:
```python
def __init__(self, name="Bhavana", age=24):
```

## Instance Methods
- Any method (besides `__init__`) with `self` as first argument
- Called by a specific object → operates on that object's data
```python
def displayEmployee(self):
    print(self.name, self.age)
```

## Attribute Access — Two Ways

**Direct (normal):**
```python
emp1.salary = 7000     # add
emp1.name = 'xyz'       # modify
del emp1.salary         # delete
```

**Function-based (memory hook — "GHS-D"):**
| Function | Purpose |
|---|---|
| `getattr(obj, name[, default])` | **G**et attribute value |
| `hasattr(obj, name)` | **H**as attribute? (True/False) |
| `setattr(obj, name, value)` | **S**et attribute (creates if missing) |
| `delattr(obj, name)` | **D**elete attribute |

## Multiple Constructors — NOT Allowed
- Python does **not support** multiple `__init__()` methods
- No error thrown — only the **last** `__init__()` definition is kept (overrides earlier ones)

### Workaround: `*args` (variable arguments)
```python
class Student:
    def __init__(self, *args):
        if len(args) == 1:
            self.name = args[0]
        elif len(args) == 2:
            self.name, self.age = args
        elif len(args) == 3:
            self.name, self.age, self.gender = args
```
- Lets one constructor handle multiple initialization scenarios based on argument count.

## One-line summary to recall instantly
> Constructor = `__init__(self, ...)`, auto-runs on object creation to set instance variables; Python allows only one per class, but `*args` can simulate multiple.

# Python Access Modifiers – Short Notes

## Three Types
| Modifier | Prefix | Accessible from |
|---|---|---|
| Public | none | anywhere |
| Protected | `_var` (single `_`) | class + subclasses |
| Private | `__var` (double `_`) | within class only |

- Python has **no real enforcement** — these are just naming **conventions**.
- All members are public by default.

## Private Access → Name Mangling
- `__age` internally becomes `_ClassName__age`
- Still accessible via `obj._ClassName__age` (not recommended)

## Property Object — encapsulation shortcut
```python
name = property(get_name, set_name)
```
- Lets you do `e1.name` / `e1.name = "x"` while actually calling getter/setter methods behind the scenes.

## One-liner to recall
> Public = no prefix, Protected = `_var`, Private = `__var` (name-mangled) — all just convention, use `property()` for clean getter/setter access.

# Python Inheritance – Short Notes

## What it is
- Child class inherits properties/methods of a parent (base) class
- 'IS A' relationship → e.g., Car IS A Vehicle

## Syntax
```python
class Parent:
    ...
class Child(Parent):
    ...
```

## 5 Types of Inheritance
| Type | Meaning |
|---|---|
| Single | one child ← one parent |
| Multiple | one child ← multiple parents |
| Multilevel | grandparent → parent → child (chain) |
| Hierarchical | multiple children ← one parent |
| Hybrid | combination of above types |

## Method Resolution Order (MRO)
- Decides which method Python calls when multiple parents define it
- Order: **bottom → top** (child first, then parents left→right)
- Check via `ClassName.mro()`

## `super()` Function
- Used inside child class to call parent's methods/constructor
```python
class Child(Parent):
    def __init__(self, msg):
        super().__init__(msg)
```

## One-liner to recall
> Inheritance = child class reuses parent's code; 5 types (Single, Multiple, Multilevel, Hierarchical, Hybrid); MRO decides method lookup order; `super()` calls the parent.

# Python Multiple Inheritance – Short Notes

## What it is
- A child class inherits from **more than one** parent class
```python
class Child(Father, Mother):
    pass
```
- Child gets access to methods/attributes of all parents

## Same Method Name in Multiple Parents → MRO decides
- **MRO (Method Resolution Order)**: Child → Parents (left to right as listed) → object
- Uses **C3 linearization algorithm**
- Check via: `ClassName.mro()` or `ClassName.__mro__`

## `super()` in Multiple Inheritance
- Strictly follows MRO chain (not just "go to direct parent")
- Each class's `super().method()` call passes to the **next class in MRO**, not necessarily its own parent

## Diamond Problem
- Occurs when: `B(A)`, `C(A)`, `D(B, C)` → both B and C inherit from same A
- Ambiguity: which `show()` runs — B's or C's?
- **Python resolves via MRO** → for `D(B, C)`: order is `[D, B, C, A]` → **B's method wins** (first match in MRO)

## Pros & Cons
| Pros | Cons |
|---|---|
| Code reusability & modularity | Increases complexity |
| Combine multiple classes' functionality | Can cause Diamond Problem |
| Models complex real-world relations | Harder to debug/maintain |

## One-liner to recall
> Multiple inheritance = child inherits from 2+ parents; conflicts (including Diamond Problem) resolved via **MRO** (child → parents left-to-right → object); `super()` follows MRO chain, not direct parent.

# Python Multilevel Inheritance – Short Notes

## What it is
- A class is derived from a class, which is itself derived from another class → forms a **chain**
- Hierarchy: **Base class → Derived class → Sub-derived class**

## Syntax
```python
class Base:
    ...
class Derived(Base):
    ...
class SubDerived(Derived):
    ...
```
- `SubDerived` object can access methods from **all** classes up the chain

## MRO in Multilevel Inheritance
- Follows **depth-first**: current class → parent → grandparent → ... → `object`
- If same method name exists at multiple levels → **closest one (nearest in chain) wins**
- Check via `ClassName.mro()`

## Method Overriding
- If child defines same method as parent → **child's version overrides** parent's
```python
class Vehicle:
    def start(self): return "Vehicle starts"
class Car(Vehicle):
    def start(self): return "Car starts"
class SportsCar(Car):
    def start(self): return "Sports Car starts"

SportsCar().start()  # → "Sports Car starts"
```

## One-liner to recall
> Multilevel inheritance = chain (Base → Derived → Sub-derived); MRO resolves same-named methods depth-first (nearest class wins); child method always **overrides** parent's.

# Python Polymorphism – Short Notes

## What it is
- Same function/method behaves differently in different contexts
- Easy in Python since it's dynamically typed

## 4 Ways to Implement (memory hook — "DOMM")

### 1. **D**uck Typing
- "If it walks like a duck & quacks like a duck → it's a duck"
- Object's **methods matter, not its type/class**
```python
def makeSound(duck):
    print(duck.sound())   # works for any object with .sound()
```

### 2. **O**perator Overloading
- Redefine behavior of operators (`+`, `-`, etc.) using dunder methods
```python
def __add__(self, other):
    return Vector(self.a + other.a, self.b + other.b)
```

### 3. **M**ethod **O**verriding
- Child class redefines a parent's method with same name, different logic
```python
class Circle(Shape):
    def draw(self): print("Draw a circle")
class Rectangle(Shape):
    def draw(self): print("Draw a rectangle")
```
- Same method call → different output per object type

### 4. **M**ethod Overloading
- Same method name, different number of args
- **Not natively supported** in Python — simulate using `*args`
```python
def add(*nums):
    return sum(nums)

add(10, 25)      # 35
add(10, 25, 35)  # 70
```

## One-liner to recall
> Polymorphism = one interface, many behaviors — via **D**uck typing (type doesn't matter, methods do), **O**perator overloading (`__add__` etc.), Method **O**verriding (child redefines parent method), Method **O**verloading (simulated via `*args`).

# Python Method Overriding – Short Notes

## What it is
- Subclass defines a method with **same name** as one in its superclass
- Python decides at **runtime** which version to call, based on actual object type
- Used to give **different/special functionality** in child class

## Basic Example
```python
class Parent:
    def myMethod(self):
        print("Calling parent method")

class Child(Parent):
    def myMethod(self):
        print("Calling child method")

Child().myMethod()   # → "Calling child method"
```

## Overriding + `super()` (real use case)
```python
class Employee:
    def __init__(self, nm, sal):
        self.name = nm
        self.salary = sal
    def getSalary(self):
        return self.salary

class SalesOfficer(Employee):
    def __init__(self, nm, sal, inc):
        super().__init__(nm, sal)   # call parent constructor
        self.incnt = inc
    def getSalary(self):            # override
        return self.salary + self.incnt
```
- `super().__init__()` → reuses parent's setup logic
- `getSalary()` overridden → adds incentive on top of base salary

## Base Overridable Methods (dunder methods, all classes inherit from `object`)
| Method | Purpose | Sample Call |
|---|---|---|
| `__init__(self, ...)` | Constructor | `obj = ClassName(args)` |
| `__del__(self)` | Destructor | `del obj` |
| `__repr__(self)` | Evaluatable string repr | `repr(obj)` |
| `__str__(self)` | Printable string repr | `str(obj)` |

## One-liner to recall
> Method overriding = child redefines parent's method (same name, new logic); `super()` still lets you reuse parent logic inside the override; dunder methods (`__init__`, `__del__`, `__repr__`, `__str__`) are commonly overridden.

# Python Method Overriding – Short Notes

## What it is
- Subclass defines a method with **same name** as one in its superclass
- Python decides at **runtime** which version to call, based on actual object type
- Used to give **different/special functionality** in child class

## Basic Example
```python
class Parent:
    def myMethod(self):
        print("Calling parent method")

class Child(Parent):
    def myMethod(self):
        print("Calling child method")

Child().myMethod()   # → "Calling child method"
```

## Overriding + `super()` (real use case)
```python
class Employee:
    def __init__(self, nm, sal):
        self.name = nm
        self.salary = sal
    def getSalary(self):
        return self.salary

class SalesOfficer(Employee):
    def __init__(self, nm, sal, inc):
        super().__init__(nm, sal)   # call parent constructor
        self.incnt = inc
    def getSalary(self):            # override
        return self.salary + self.incnt
```
- `super().__init__()` → reuses parent's setup logic
- `getSalary()` overridden → adds incentive on top of base salary

## Base Overridable Methods (dunder methods, all classes inherit from `object`)
| Method | Purpose | Sample Call |
|---|---|---|
| `__init__(self, ...)` | Constructor | `obj = ClassName(args)` |
| `__del__(self)` | Destructor | `del obj` |
| `__repr__(self)` | Evaluatable string repr | `repr(obj)` |
| `__str__(self)` | Printable string repr | `str(obj)` |

## One-liner to recall
> Method overriding = child redefines parent's method (same name, new logic); `super()` still lets you reuse parent logic inside the override; dunder methods (`__init__`, `__del__`, `__repr__`, `__str__`) are commonly overridden.

# Python Method Overloading – Short Notes

## What it is
- Same method name, **different parameters** (count/type)
- **Python does NOT support it natively** — last definition overrides earlier ones (no error, but wrong behavior/`TypeError` on old-arity calls)

## Why native attempt fails
```python
class example:
    def add(self, a, b): return a+b
    def add(self, a, b, c): return a+b+c   # overrides above

obj.add(10,20)  # ❌ TypeError: missing 'c'
```

## Workaround 1: Default Arguments (`None`)
```python
class example:
    def add(self, a=None, b=None, c=None):
        if a is not None and b is not None and c is not None:
            return a+b+c
        elif a is not None and b is not None:
            return a+b

obj.add(10,20,30)  # → 60
obj.add(10,20)     # → 30
```
- Single method handles multiple argument counts

## Workaround 2: `multipledispatch` module (third-party)
```bash
pip install multipledispatch
```
```python
from multipledispatch import dispatch

class example:
    @dispatch(int, int)
    def add(self, a, b): return a+b

    @dispatch(int, int, int)
    def add(self, a, b, c): return a+b+c
```
- `@dispatch(types...)` picks the right version based on **argument types/count**

## One-liner to recall
> Python has **no native method overloading** — last def wins; simulate via **default args (`=None`)** or **`@dispatch`** decorator from `multipledispatch` package.


# Python Dynamic Binding & Duck Typing – Short Notes

## Dynamic Binding
- Method/attribute resolved at **runtime**, not compile time
- Closely tied to **polymorphism** + **method overriding**
- Python picks the correct method based on the **object's actual type**, at call time

```python
class shape:
    def draw(self): print("draw method")
class circle(shape):
    def draw(self): print("Draw a circle")
class rectangle(shape):
    def draw(self): print("Draw a rectangle")

for shp in [circle(), rectangle()]:
    shp.draw()
# → "Draw a circle", "Draw a rectangle" (bound dynamically per object)
```

## Duck Typing
- "If it walks like a duck & quacks like a duck → it's a duck"
- What matters: **does the object have the required method/attribute?** (not its class/type)
- Enables flexibility & code reuse — objects of unrelated types used interchangeably if they support the needed behavior

```python
def duck_function(obj):
    obj.draw()

for obj in [circle(), rectangle(), area()]:
    duck_function(obj)
# circle & rectangle → work (have draw())
# area → AttributeError (no draw() method)
```

## Key relationship
- Dynamic binding = **how** Python resolves calls at runtime (via class hierarchy)
- Duck typing = **broader** idea — behavior/interface matters more than type/class at all

## One-liner to recall
> Dynamic binding = method resolved at runtime based on object's class; Duck typing = "if it has the method, it works" — behavior over type, no inheritance required.

# Python Dynamic Typing – Short Notes

## Static Typing (C/C++, Java) vs Dynamic Typing (Python)
| Static Typing | Dynamic Typing |
|---|---|
| Variable + type declared **before** assigning value | No type declaration needed |
| Only that type's value allowed → **compile-time error** otherwise | Same variable can hold **any type** |
| Type is tied to the **variable** | Type is tied to the **object/value**, not variable |

## Why Python is Dynamically Typed
- A Python variable is just a **label/reference** to an object in memory — not a fixed memory slot
- Since it's just a label, it can be reassigned to point to **any type of object**
- **Type belongs to the object, not the variable**

```python
var = "Hello"
print(type(var))   # <class 'str'>

var = 25.50
print(type(var))   # <class 'float'>

var = (10, 20, 30)
print(type(var))   # <class 'tuple'>
```
- Each reassignment → new object with a new `id()`; `var`'s type changes accordingly

## Pros & Cons
- ✅ Flexible, less rigid than C/C++/Java
- ⚠️ Prone to **runtime errors** (no compile-time type check) — need careful coding

## One-liner to recall
> Python = dynamically typed → variable is just a label, type belongs to the object it points to, so reassigning gives it a new type; flexible but riskier (runtime errors, not caught at compile time).

# Python Abstraction – Short Notes

## What it is
- Show only **relevant/essential data**, hide internal implementation details
- Reduces complexity, increases development efficiency

## Two Types
| Type | Meaning |
|---|---|
| **Data Abstraction** | Hides actual data via a data structure; internal working stays hidden |
| **Process Abstraction** | Hides underlying implementation of a process/logic |

## Abstract Class
- A class that **cannot be instantiated** directly (no object creation)
- Used only as a **base/parent class**

### Rules to Create One
1. Must inherit from `ABC` (from `abc` module)
2. Must have **at least one abstract method** (decorated `@abstractmethod`)

```python
from abc import ABC, abstractmethod

class demo(ABC):
    @abstractmethod
    def method1(self):
        print("abstract method")
    def method2(self):
        print("concrete method")   # normal method allowed too
```

- Trying `demo()` → ❌ `TypeError: Can't instantiate abstract class`

## Abstract Method Overriding
- Child class **must override** the abstract method, else it also can't be instantiated
```python
class concreteclass(democlass):
    def method1(self):
        super().method1()   # can still call parent's version

obj = concreteclass()
obj.method1()   # → "abstract method"
obj.method2()   # → "concrete method"
```

## One-liner to recall
> Abstraction = hide details, show only essentials; Abstract class = inherits `ABC` + has `@abstractmethod` → can't be instantiated directly; child **must override** the abstract method to become instantiable.


# Python Encapsulation – Short Notes

## What it is
- Bundling **data (attributes) + methods** into a single unit (class)
- Data members hidden from outside; accessible only via class's own methods
- Prevents **direct access** to object's data → protects internal state

## Public vs Private (no true enforcement in Python)
- Unlike C++/Java (which have `public`/`protected`/`private` keywords), **Python has none**
- By default → **all members are public**

```python
class Student:
    def __init__(self, name, marks):
        self.name = name       # public — accessible directly
        self.marks = marks

s1 = Student("Rajaram", 50)
print(s1.name)   # ✅ works fine
```

## Emulating Private Members
- Prefix with **double underscore** `__var` → private (convention only)
```python
class Student:
    def __init__(self, name, marks):
        self.__name = name
        self.__marks = marks
    def studentdata(self):
        print(self.__name, self.__marks)   # ✅ accessible inside class

s1 = Student("Rajaram", 50)
s1.studentdata()     # ✅ works
s1.__name             # ❌ AttributeError (blocked from outside)
```

## Name Mangling
- Python renames `__var` internally to `_ClassName__var`
- Can still be accessed (not recommended) via:
```python
s1._Student__name    # returns the "private" value
```

## Key takeaway
- Python doesn't **enforce** true encapsulation like Java/C++
- It uses **naming convention (`__var`)** + relies on programmer discipline, not strict access control

## One-liner to recall
> Encapsulation = bundle data + methods, hide data from outside; Python fakes private access via `__var` (name mangling → `_ClassName__var`), but nothing is truly blocked — it's convention, not enforcement.

# Python Interfaces – Short Notes

## What it is
- A blueprint: methods have only **signature/prototype**, no implementation body
- Implementing class **must provide** the actual logic
- Method with no executable code = **abstract method**
- Python has **no `interface` keyword** (unlike Java/Go) → uses `ABC` + `@abstractmethod`

## Interface vs Abstract Class
| Abstract Class | Interface |
|---|---|
| Can have some non-abstract (concrete) methods | **All** methods must be abstract |
| Implementing class may not need to override everything | Implementing class **must override all** methods |

## Rules
1. All interface methods must be abstract
2. Cannot instantiate an interface directly
3. Implementing class must define **every** method
4. If not all methods implemented → that class must also be declared abstract

## 1. Formal Interface (using ABC)
```python
from abc import ABC, abstractmethod

class demoInterface(ABC):
    @abstractmethod
    def method1(self): pass
    @abstractmethod
    def method2(self): pass

class concreteclass(demoInterface):
    def method1(self): print("This is method1")
    def method2(self): print("This is method2")

obj = concreteclass()
obj.method1(); obj.method2()
```

## 2. Informal Interface (Duck Typing style)
- Just a normal class with methods meant to be overridden
- **No enforcement** — compiler won't stop you if you skip a method
```python
class demoInterface:
    def displayMsg(self): pass

class newClass(demoInterface):
    def displayMsg(self): print("This is my message")

newClass().displayMsg()
```
- Works on **duck typing** principle: call the method if it exists, don't check type

## One-liner to recall
> Interface = all-abstract blueprint; Python uses `ABC` + `@abstractmethod` (Formal) or a plain overridable class relying on duck typing (Informal) — difference from abstract class: interface = **all** methods abstract, must override all.

# Python Packages – Short Notes

## Module vs Package
| Module | Package |
|---|---|
| Single `.py` file (classes, functions, etc.) | **Folder** containing one or more modules |
| — | Must have an `__init__.py` file (can be empty) |

## Folder Structure Example
```
packagedemo/
├── mypackage/
│   ├── __init__.py
│   ├── mathfunctions.py
│   └── areafunctions.py
└── example.py
```

## Creating & Using a Package
1. Create outer folder → inner package folder → add module `.py` files
2. Add empty `__init__.py` inside package folder
3. Import functions using dotted path:
```python
# example.py
from mypackage.areafunctions import rectangle
from mypackage.mathfunctions import average

rectangle(10, 20)   # 200
average(10, 20)     # 15.0
```

## `__init__.py` — Define Package List
- Used to **expose selected functions** directly at package level (shortcuts)
```python
# __init__.py
from .areafunctions import circle
from .mathfunctions import sum, power
```
- Now can import **directly from package**, skipping module name:
```python
from mypackage import power, circle
```

## Package Installation (make it usable anywhere)
- Create `setup.py` in parent folder:
```python
from setuptools import setup
setup(name='mypackage', version='0.1', packages=['mypackage'], ...)
```
- Install via:
```bash
pip3 install .
```
- After install → import from **anywhere** in the system:
```python
import mypackage
mypackage.circle(5)   # 78.539...
```

## One-liner to recall
> Module = single `.py` file; Package = folder of modules + `__init__.py`; `__init__.py` can re-export functions for direct package-level access; `setup.py` + `pip install .` makes the package globally importable.

# Python Inner Classes – Short Notes

## What it is
- A class defined **inside another class** (also called **nested class**)
- Inner class object becomes an **attribute** of the outer class
- Inner class doesn't formally inherit from outer, but can access it via the outer object

## Syntax
```python
class outer:
    def __init__(self):
        pass
    class inner:
        def __init__(self):
            pass
```

## Basic Example
```python
class student:
    def __init__(self):
        self.name = "Ashish"
        self.subs = self.subjects()   # inner class instance = attribute
    def show(self):
        print("Name:", self.name)
        self.subs.display()
    class subjects:
        def __init__(self):
            self.sub1 = "Phy"
            self.sub2 = "Che"
        def display(self):
            print("Subjects:", self.sub1, self.sub2)

student().show()
# Name: Ashish
# Subjects: Phy Che
```
- Can also access independently: `student().subjects().display()`

## Types of Inner Classes

### 1. Multiple Inner Class
- Outer class has **more than one** inner class (siblings), each independent
```python
class Organization:
    def __init__(self):
        self.inner1 = self.Department1()
        self.inner2 = self.Department2()
    class Department1:
        def displayDepartment1(self): print("In Department 1")
    class Department2:
        def displayDepartment2(self): print("In Department 2")
```

### 2. Multilevel Inner Class
- Inner class **itself contains another inner class** → nested chain
```python
class Organization:
    class Department:
        def __init__(self):
            self.innerTeam = self.Team1()
        class Team1:
            def displayTeam(self): print("Team 1")
```
- Access: `outer.inner.innerTeam.displayTeam()`

## One-liner to recall
> Inner class = class inside class, becomes attribute of outer; **Multiple** = several sibling inner classes; **Multilevel** = inner class containing another inner class (chain nesting).

# Python Anonymous Class & Objects – Short Notes

## Background
- `type()` function returns the class an object belongs to
- Every class (built-in or user-defined) is itself an **object of type `class`**
```python
type(int)      # <class 'type'>
type(myclass)  # <class 'type'>
```

## `type()` — 3-argument version (dynamic class creation)
```python
newclass = type(name, bases, dict)
```
| Argument | Meaning |
|---|---|
| `name` | Class name → becomes `__name__` |
| `bases` | Tuple of parent classes (empty if none) |
| `dict` | Namespace dict — attributes/methods |

## Creating an Anonymous Class
- Pass **empty string** as `name` → class has no name → "anonymous"
```python
anon = type('', (object,), {})
```

## Creating an Anonymous Object
```python
obj = anon()
print(type(obj))   # <class '__main__.'>
```

## Adding Attributes/Methods Dynamically
```python
def getA(self):
    return self.a

obj = type('', (object,), {
    'a': 5,
    'b': 6,
    'getA': getA,
    'getB': lambda self: self.b
})()

print(obj.getA(), obj.getB())   # 5 6
```
- Regular function → normal method
- `lambda` → quick inline method

## One-liner to recall
> Anonymous class = created via `type('', (object,), {...})` (no name, dynamic dict of attrs/methods); useful for creating classes/objects on the fly without formal `class` syntax.

# Python Singleton Class – Short Notes

## What it is
- A class that allows **only one object/instance** to be created (Singleton design pattern)
- Repeated creation attempts → returns the **same existing instance**
- Useful for optimizing memory in heavy operations (e.g., DB connections)

## 2 Ways to Implement

### 1. Using `__init__` (+ static method + check)
```python
class Singleton:
    __uniqueInstance = None

    @staticmethod
    def createInstance():
        if Singleton.__uniqueInstance == None:
            Singleton()
        return Singleton.__uniqueInstance

    def __init__(self):
        if Singleton.__uniqueInstance != None:
            raise Exception("Object exist!")
        else:
            Singleton.__uniqueInstance = self

obj1 = Singleton.createInstance()
obj2 = Singleton.createInstance()
# obj1 and obj2 → same object
```
- `__init__` raises exception if instance already exists
- Static method `createInstance()` controls object creation flow

### 2. Using `__new__` (cleaner, more common)
```python
class SingletonClass:
    _instance = None

    def __new__(cls):
        if cls._instance is None:
            cls._instance = super(SingletonClass, cls).__new__(cls)
        return cls._instance

obj1 = SingletonClass()
obj2 = SingletonClass()
# obj1 and obj2 → same object
```
- `__new__` is called **before** `__init__`, actually creates the instance
- Check `cls._instance is None` → only create once, reuse afterward

## Key Difference
| `__init__` approach | `__new__` approach |
|---|---|
| Blocks creation via exception | Controls creation at object-allocation level |
| Needs separate static method to get instance | Direct instantiation (`SingletonClass()`) works |

## One-liner to recall
> Singleton = only one instance ever; implement via `__init__` (check + raise exception) or `__new__` (check `cls._instance`, override object creation) — `__new__` is the cleaner/preferred approach.

# Python Wrapper Classes – Short Notes

## What it is
- Functions in Python are **first-order objects** → can be passed as args, wrapped inside other functions → this pattern = **decorator**
- Same idea can be applied to **classes** → wrapping a class's logic inside another class using a decorator
- Used to **modify/manage class behavior** after instantiation, without changing original class code

## How it Works
1. Original class (`Wrapped`) is passed as an argument to a decorator function
2. Inside, a `Wrapper` class is defined — it **holds an instance** of the original class internally
3. Wrapper exposes methods that delegate to the wrapped object's attributes/methods
4. The decorator function **returns the `Wrapper` class**, replacing the original

## Example
```python
def decorator_function(Wrapped):
    class Wrapper:
        def __init__(self, x):
            self.wrap = Wrapped(x)      # instance of original class stored inside
        def print_name(self):
            return self.wrap.name

    return Wrapper

@decorator_function
class Wrapped:
    def __init__(self, x):
        self.name = x

obj = Wrapped('TutorialsPoint')   # actually creates a Wrapper object now
print(obj.print_name())           # → "TutorialsPoint"
```
- `@decorator_function` replaces `Wrapped` with `Wrapper` at class-definition time
- `obj` is really a `Wrapper` instance, internally holding the real `Wrapped` object (`self.wrap`)

## One-liner to recall
> Wrapper class = a class decorator that wraps another class's instance inside itself (`self.wrap = Wrapped(x)`), letting you add/manage behavior around the original class without modifying it directly.

# Python Enums – Short Notes

## What it is
- Assigns **fixed constant values** to a set of names (identifiers), so each name maps to a value
- Use `Enum` class from **`enum` module** (standard library) as parent
- Member names conventionally written in **UPPERCASE**

## Basic Example
```python
from enum import Enum

class subjects(Enum):
    ENGLISH = 1
    MATHS = 2
    SCIENCE = 3
    SANSKRIT = 4

obj = subjects.MATHS
print(type(obj))   # <enum 'subjects'>
```

## Duplicate Values
- **Multiple members CAN share the same value** by default
- To **forbid duplicates** → use `@unique` decorator
```python
from enum import Enum, unique

@unique
class subjects(Enum):
    ENGLISH = 1
    MATHS = 2
    SANSKRIT = 2   # ❌ raises ValueError (duplicate value)
```

## Alternative Way to Create Enum (functional API)
```python
subjects = Enum("subjects", "ENGLISH MATHS SCIENCE SANSKRIT")
print(subjects.ENGLISH)   # subjects.ENGLISH
```
- Auto-assigns values 1, 2, 3... in order

## Accessing Members — 2 Modes
| Mode | Access via |
|---|---|
| **Value** | `obj.value` |
| **Name** | `obj.name` |

```python
obj = subjects.SANSKRIT
print(obj.name)    # SANSKRIT
print(obj.value)   # "S"
```

## Iterating Through Enum
```python
for sub in subjects:
    print(sub.name, sub.value)
```
- Iterates in **definition order**

## Reverse Access
- `subjects("E")` → returns member by **value**
- `subjects["ENGLISH"]` → returns member by **name**

## One-liner to recall
> Enum = named constants via `Enum` class; `@unique` blocks duplicate values; access via `.name`/`.value`; iterate with `for`; lookup by value `Enum(val)` or by name `Enum[name]`.

# Python Reflection – Short Notes

## What it is
- Ability to **extract info about an object at runtime** — its type, attributes, class relationships, etc.
- Also called **introspection**

## 8 Reflection Functions (memory hook — "T-I-I-C-G-S-H-D")

### 1. `type()` — tells the class of an object
```python
type(10)        # <class 'int'>
type(obj)       # <class '__main__.test'>
```

### 2. `isinstance(obj, class)` — is object an instance of class? → **True/False**
```python
isinstance(10, int)        # True
isinstance([1,2], tuple)   # False
```
- Even classes are objects of `object` class → `isinstance(int, object)` → True

### 3. `issubclass(class1, class2)` — is class1 a subclass of class2? (works on **classes**, not instances)
```python
issubclass(int, object)   # True (all classes derive from object)
```

### 4. `callable(obj)` — can it be invoked like a function? → **True/False**
```python
callable(abs)        # True (function)
callable("Hello")    # False (string)
```
- A class instance is callable **only if** it defines `__call__()`

### 5. `getattr(obj, "attr")` — get attribute's value
```python
getattr(obj, "name")   # "Manav"
```

### 6. `setattr(obj, "attr", value)` — add/modify attribute
```python
setattr(obj, "age", 20)
```

### 7. `hasattr(obj, "attr")` — does attribute exist? → **True/False**
```python
hasattr(obj, "age")   # True/False
```

### 8. `dir(obj)` — list of all attributes/methods (own + inherited)
```python
dir(int)     # lists all int's methods/attrs
dir(obj)     # lists instance's + class's + base class's attrs
```
- No argument → returns names in current scope

## One-liner to recall
> Reflection = inspect objects at runtime via `type()`, `isinstance()`, `issubclass()`, `callable()`, `getattr()`, `setattr()`, `hasattr()`, `dir()` — covers type checking, class hierarchy, attribute access, and callability.

# Python Dataclass – Short Notes

## What it is
- `@dataclass` decorator (from `dataclasses` module) **auto-generates special methods**: `__init__()`, `__repr__()`, `__eq__()`, etc.
- Reduces **boilerplate code** in class definitions
- Available in **Python 3.7+**

## Basic Usage
```python
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    age: int
    percent: float

s1 = Student("Alice", 20, 90.0)
print(s1)          # Student(name='Alice', age=20, percent=90.0)
print(s1 == s2)     # auto-generated __eq__
```
- Without `@dataclass`, you'd manually write `__init__`, `__repr__`, `__eq__` yourself

## Decorator Options
```python
@dataclass(init=True, repr=True, eq=True, order=False, unsafe_hash=False, frozen=False)
```
| Option | Default | Purpose |
|---|---|---|
| `init` | True | auto `__init__()` |
| `repr` | True | auto `__repr__()` (readable string) |
| `eq` | True | auto `__eq__()` (== comparison) |
| `order` | False | adds `<`, `>` etc. for sorting |
| `unsafe_hash` | False | controls `__hash__()` generation |
| `frozen` | False | makes instance **immutable** |

## Default Values
```python
@dataclass
class Student:
    name: str
    age: int
    percent: float = 0.0   # default if not passed
```

## Mutable Default Values → use `field(default_factory=...)`
```python
from dataclasses import dataclass, field
from typing import List

@dataclass
class Course:
    name: str
    students: List[str] = field(default_factory=list)
```
- ⚠️ Never use `= []` directly → shared across all instances (dangerous bug)
- `default_factory` ensures each instance gets its **own separate list**

## Frozen (Immutable) Dataclass
```python
@dataclass(frozen=True)
class Point:
    x: int
    y: int

p = Point(1, 2)
p.x = 10   # ❌ raises FrozenInstanceError
```

## `__post_init__()` — extra logic after auto `__init__`
```python
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = 0.0

    def __post_init__(self):
        self.area = self.width * self.height
```

## Convert to Dictionary
```python
from dataclasses import asdict
asdict(student)   # → {'name': 'Alice', 'age': 20, ...}
```

## One-liner to recall
> `@dataclass` = auto-generates `__init__`, `__repr__`, `__eq__`; use `field(default_factory=...)` for mutable defaults, `frozen=True` for immutability, `__post_init__()` for extra setup logic, `asdict()` to convert to dict.
