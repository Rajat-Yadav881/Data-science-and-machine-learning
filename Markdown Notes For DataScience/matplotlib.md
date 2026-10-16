# Data Visualization with Matplotlib

## Data Visualization Importance

- Helps simplify large datasets into understandable visuals.
- Useful for company growth analysis, trends, and decision-making.
- Graphs, charts, and plots make complex data easier to interpret.

## Matplotlib Library (Python)

- A core library for plotting in Python.
- Must be installed (`pip install matplotlib`).
- Imported into Python scripts for visualization tasks.

## Types of Plots Covered

| Plot Type | Purpose |
|---|---|
| Line Plot | Shows trends over time |
| Scatter Plot | Shows relationship between variables |
| Step Plot | Shows stepwise changes in data |
| Box Plot | Shows distribution, quartiles, outliers |
| Pie Chart | Shows percentage breakdowns |
| Area Plot | Shows cumulative values |

## Usage Flow

1. Install Matplotlib.
2. Import into Python (`import matplotlib.pyplot as plt`).
3. Use functions like `plt.plot()`, `plt.scatter()`, `plt.boxplot()`, etc.
4. Customize with labels, titles, legends.
5. Show the plot using `plt.show()`.

## Key Takeaway

- Data visualization is essential in ML workflows.
- Matplotlib is versatile and supports multiple chart types.
- Helps convert raw data into meaningful insights.

# Jupyter Notebook – Short Notes

## Jupyter Notebook kya hai?
- Browser-based tool jisme Python code likhkar run kar sakte hain.
- Koi alag software download nahi karna padta; ye aapke default browser (jaise Chrome) me khulta hai.

## Install karna
1. Command Prompt kholein.
2. Install command chalayein: `pip install notebook`
3. Install hone me internet speed ke hisaab se thoda time lagta hai.

## Start / Open karna
1. Command Prompt me likhein: `jupyter notebook` aur Enter dabayein.
2. Notebook default browser me khul jata hai.
3. Yahan aapke system ki saari files aur folders dikhte hain.

## Naya Notebook banana
- Upar right me **New** par click karein → **Python 3** select karein.
- Nayi `.ipynb` file khul jati hai jahan code likh sakte hain.
- File ka naam badalne ke liye upar "Untitled" par click karke naya naam (jaise *demo*) likhein.
- File menu me New, Open, Save jaise options milte hain.

## Code run karna
- Python code run karne ke liye **interpreter (kernel)** chahiye hota hai; Jupyter ye khud handle karta hai.
- Cell me code likhein, jaise `print("Hello")`, aur **Ctrl + Enter** (ya Shift + Enter) se run karein.
- Cell ke side ke numbers `In [1]`, `In [2]` batate hain ki cell kitni baar run hua.

## Matplotlib use karna
- Import karein: `import matplotlib.pyplot as plt`
- Data se graph (jaise bar chart) banakar `plt.show()` se dikha sakte hain.
- Colors specify karne se graph colorful ban jata hai; default plot me colors limited hote hain.

## Files ke saath kaam
- Jupyter ke home page par **Upload** option se apni files/notebooks add kar sakte hain.
- Files download karke kisi bhi folder (jaise Desktop) me save kar sakte hain.

## Key Takeaways
- Jupyter Notebook beginners ke liye Python practice karne ka aasan tareeka hai.
- Code, output aur graphs ek hi jagah dikhte hain.
- Data visualization (Matplotlib) ke liye bahut useful hai.


# Matplotlib Bar Plot – Short Notes

## Basic Bar Plot
- Sabse pehle Matplotlib import karein: `import matplotlib.pyplot as plt`
- Bar plot ke liye do cheezein chahiye: **x** (categories, jaise programming languages: Python, Java, C++) aur **y** (unki values).
- Plot banane ke liye `plt.bar(x, y)` use hota hai, aur `plt.show()` se graph dikhta hai.

```python
import matplotlib.pyplot as plt

x = ["Python", "Java", "C++"]
y = [50, 30, 20]

plt.bar(x, y)
plt.show()
```

## Graph ko Customize karna
- **Title aur labels:** `plt.title()`, `plt.xlabel()`, `plt.ylabel()` se heading aur axis names add karein.
- **Color:** `color` parameter se bars ka color badal sakte hain.
- **Width:** `width` parameter se bars ko patla ya mota kar sakte hain (bars zyada chipke hon to width kam karein).

## Horizontal Bar Plot
- Bars ko seedha (vertical) ki jagah aadha (horizontal) dikhane ke liye `plt.barh()` use karein.

## Multiple Bars (Grouped Bar Plot)
- Ek hi graph me do ya zyada data sets compare karne ke liye bars ko **ek dusre ke paas (side by side)** rakh sakte hain.
- Iske liye x positions me thoda offset dekar width adjust ki jati hai, taaki bars overlap na karein.

## Stacked Bar Plot
- Bars ko **ek dusre ke upar** stack karne ke liye `bottom` parameter use hota hai.
- Isse total aur uske parts ek saath dikhte hain.

## Legend (Labels)
- Bars me `label` dene ke baad hi legend dikhta hai; `label` na ho to koi label nahi dikhega.
- `plt.legend()` se legend dikhayein, aur `loc` (location) parameter se uski position set karein.

## Key Takeaways
- `plt.bar()` categories ko compare karne ka simple tareeka hai.
- Color, width, title aur labels se graph ko readable banaya ja sakta hai.
- Grouped aur stacked bars se multiple data sets ek hi graph me dikha sakte hain.

## For Code Refer Jupyter File matplotlib1.py in Link:https://github.com/Rajat-Yadav881/Numpy-And-Pandas


# Matplotlib Histogram – Short Notes

## What is a Histogram?
- A histogram shows the **distribution of numerical data** by grouping values into ranges called **bins**.
- Unlike a bar plot (which compares categories), a histogram shows **how often values fall in each range**.
- Best for a large amount of data.
- Function: `plt.hist(data, ...)`

## Basic Histogram

```python
import matplotlib.pyplot as plt

data = [15, 16, 40, 27, 38, 36, 16, 19, 14, 31, 40, 38, 25, 12,
        32, 28, 32, 52, 38, 41, 41, 12, 55, 51, 44, 12, 55, 24]

plt.hist(data)
plt.show()
```

> Tip: Store your data in a variable once and reuse it, so the data doesn't change every time you run the code.

## Title and Labels

```python
plt.title("Histogram")
plt.xlabel("Python")
plt.ylabel("No.")
```

## Important Parameters

| Parameter | What it does | Example |
|---|---|---|
| `color` | Changes bar color (default is blue) | `color='m'` |
| `edgecolor` | Adds an outline to each bar so bars are easier to tell apart | `edgecolor='b'` |
| `bins` | Sets the number of bins or the exact bin ranges | `bins=10` or `bins=[10,20,30,40,50,60]` or `bins='auto'` |
| `range` | Limits the data range considered | `range=(10, 60)` |
| `cumulative` | Shows running totals; `-1` reverses the cumulative order | `cumulative=True` / `cumulative=-1` |
| `bottom` | Starting baseline of the bars | `bottom=10` |
| `align` | Bar alignment relative to bin edges: `'left'`, `'mid'`, `'right'` | `align='mid'` |
| `histtype` | Style: `'bar'`, `'barstacked'`, `'step'`, `'stepfilled'` | `histtype='step'` |
| `orientation` | `'vertical'` (default) or `'horizontal'` | `orientation='horizontal'` |
| `rwidth` | Relative width of bars (a number like `0.8`, not a string) | `rwidth=0.8` |
| `log` | Uses a logarithmic scale on the count axis | `log=True` |
| `label` | Name shown in the legend | `label="python"` |

## Vertical Reference Line, Legend and Grid

```python
plt.axvline(45, color='y', label="line")   # vertical line at x = 45
plt.legend()                               # shows labels
plt.grid()                                 # shows grid lines
```

- `plt.axvline(x)` splits the graph into two parts at position `x`. Use `plt.axhline(y)` for a horizontal line.

## Your Practice Code (cleaned up)

```python
import matplotlib.pyplot as plt

no = [15, 16, 40, 27, 38, 36, 16, 19, 14, 31, 40, 38, 25, 12,
      32, 28, 32, 52, 38, 41, 41, 12, 55, 51, 44, 12, 55, 24,
      36, 30, 12, 40, 19, 51, 14, 20, 25, 22, 12, 48, 58, 57,
      23, 41, 38, 12, 15, 52, 35, 59]

l = [10, 20, 30, 40, 50, 60]   # bin edges

plt.hist(no,
         color='m',
         bins=l,
         edgecolor='b',
         cumulative=-1,       # reversed cumulative counts
         bottom=10,
         align='mid',
         label="python")
# Other options to try:
# orientation='horizontal', rwidth=0.8, log=True, histtype='step'

plt.title("Rajat Histogram")
plt.xlabel("Python")
plt.ylabel("No.")

plt.axvline(45, color='y', label="line")

plt.legend()
plt.grid()
plt.show()
```

### Small notes on the code
- Add `import matplotlib.pyplot as plt` at the top, otherwise `plt` is not defined.
- With `bins=l`, data below 10 or above 60 is ignored; `l` is a list, so don't write `bins='l'`.
- `rwidth` must be a number between 0 and 1; `rwidth=''` will cause an error.
- With `bottom=10`, every bar starts at 10 instead of 0, which can make counts look larger than they are.

## Key Takeaways
- Use `plt.hist()` to see how data is spread across ranges.
- `bins` is the most important parameter: it controls how the data is grouped.
- `histtype`, `orientation`, `cumulative`, and `log` change how the histogram is displayed.
- `axvline()`, `legend()`, and `grid()` make the chart easier to read.

> Note: The source transcript was auto-generated and noisy, so these notes cover only the clearly identifiable concepts.


# Matplotlib Pie Chart – Short Notes

## What is a Pie Chart?
- A pie chart shows how a whole is divided into parts, as **percentages / proportions**.
- Commonly used by companies to show things like profit share, salary investment, or category-wise distribution.
- Function: `plt.pie(x, ...)`

## Basic Pie Chart

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40]                 # values
y = ['c', 'c++', 'java', 'python']   # labels

plt.pie(x, labels=y)
plt.show()
```

## Important Parameters

| Parameter | What it does | Example |
|---|---|---|
| `labels` | Name of each slice | `labels=y` |
| `explode` | Pulls a slice out of the circle (one value per slice) | `explode=[0.2, 0, 0, 0]` |
| `colors` | Color of each slice | `colors=['r','orange','g','y']` |
| `autopct` | Shows the percentage on each slice | `autopct='%0.2f%%'` |
| `shadow` | Adds a shadow behind the pie | `shadow=True` |
| `radius` | Size of the pie (default is 1) | `radius=0.7` |
| `labeldistance` | Distance of labels from the center | `labeldistance=1.1` |
| `startangle` | Angle where the first slice starts | `startangle=0` |
| `textprops` | Font styling of the text (dictionary) | `textprops={'fontsize':10}` |
| `counterclock` | Direction of slices; `False` makes it clockwise | `counterclock=False` |
| `wedgeprops` | Styling of the slices (dictionary), e.g. border width | `wedgeprops={'linewidth':4}` |
| `rotatelabels` | Rotates labels along the slices | `rotatelabels=True` |

## Full Practice Code (all parameters)

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40]
y = ['c', 'c++', 'java', 'python']
ex = [0.2, 0.0, 0.0, 0.0]
c = ['r', 'orange', 'g', 'y']

plt.pie(x, labels=y, explode=ex, colors=c,
        autopct='%0.2f%%', shadow=True, radius=.7,
        labeldistance=1.1, startangle=0,
        textprops={'fontsize': 10},
        counterclock=False,
        wedgeprops={'linewidth': 4},
        rotatelabels=True)

plt.title('PiePlot')
plt.legend(loc=2)   # loc = 1, 2, 3 or 4 (corner of the legend)
plt.show()
```

- `plt.title()` adds a heading, and `plt.legend(loc=...)` shows the legend in the chosen corner.
- Tip: `wedgeprops={'linewidth': 4, 'edgecolor': 'w'}` makes the borders visible as white lines, since only the width is set in the code above.

## Dot Pie Chart
A pie with a single value fills the whole circle.

```python
import matplotlib.pyplot as plt

plt.pie([1])
plt.show()
```

## Donut Chart

### Method 1: Overlay a white pie

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40]
y = ['c', 'c++', 'java', 'python']

plt.pie(x, labels=y, radius=1.5)     # big pie
plt.pie([1], colors='w')             # white pie on top (radius 1) creates the hole
plt.show()
```

### Method 2: Overlay a white circle

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40]
y = ['c', 'c++', 'java', 'python']

plt.pie(x, labels=y, radius=1.5)

cr = plt.Circle(xy=(0, 0), radius=1, facecolor='w')
plt.gca().add_artist(cr)             # adds the circle to the current axes
plt.show()
```

- The hole size is controlled by the radius of the white pie/circle: a smaller radius gives a bigger ring.

## Nested (Double) Pie Chart
Instead of the white pie, plot a second pie with a smaller radius to get two rings.

```python
x  = [10, 20, 30, 40]
x1 = [40, 30, 20, 10]
y  = ['c', 'c++', 'java', 'python']
c  = ['r', 'orange', 'g', 'y']

plt.pie(x, labels=y, radius=1.5)
plt.pie(x1, radius=1, colors=c)
plt.show()
```

> If the two rings overlap, reduce the inner radius.

## Key Takeaways
- Use `plt.pie()` to show parts of a whole.
- `autopct` shows percentages, `explode` highlights a slice, and `colors` customizes the look.
- A donut chart is a pie chart with a white circle placed in the center.
- Multiple pies in one plot create nested pie charts.

> Note: The source transcript was auto-generated and noisy, so these notes are based mainly on your practice code and the clearly identifiable concepts from the video.