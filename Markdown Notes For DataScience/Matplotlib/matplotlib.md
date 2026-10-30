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

# Matplotlib Box Plot (Box & Whisker Plot) – Revision Notes

## What is a Box Plot?
- A box plot summarizes the **distribution of data** using five key values: minimum, Q1, median, Q3, and maximum.
- It is also called a **Box and Whisker plot**.
- Great for spotting the **spread of data and outliers**.
- Function: `plt.boxplot(data, ...)`

## Parts of a Box Plot

| Part | Meaning |
|---|---|
| **Median (Q2)** | Middle value of the sorted data (the line inside the box) |
| **Q1 (1st quartile)** | Median of the lower half (25% of data lies below) |
| **Q3 (3rd quartile)** | Median of the upper half (75% of data lies below) |
| **Box (IQR)** | Q3 − Q1, the middle 50% of the data |
| **Whiskers** | Lines extending from the box to the minimum and maximum values (within the allowed range) |
| **Caps** | Small horizontal lines at the end of the whiskers |
| **Outliers (fliers)** | Points far from the rest of the data, plotted separately |
| **Mean** | Shown only if `showmeans=True` |

## Basic Box Plot

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40, 50, 60, 70, 120]

plt.boxplot(x)
plt.show()
```

## Parameters

| Parameter | What it does | Example |
|---|---|---|
| `notch` | `True` draws a notched box (shows confidence around the median) | `notch=False` |
| `orientation` | `'vertical'` (default) or `'horizontal'` | `orientation='horizontal'` |
| `widths` | Width of the box (default is 0.5) | `widths=0.1` |
| `patch_artist` | `True` fills the box with color; `False` leaves it empty | `patch_artist=True` |
| `showmeans` | Shows the mean (a marker, green triangle by default) | `showmeans=True` |
| `whis` | Whisker length as a multiple of the IQR (default 1.5). Smaller value means shorter whiskers and more outliers | `whis=1` |
| `sym` | Symbol and color of outlier points | `sym='g+'` |
| `boxprops` | Style of the box (dictionary) | `boxprops=dict(color='r')` |
| `capprops` | Style of the caps (dictionary) | `capprops=dict(color='gold')` |
| `whiskerprops` | Style of the whiskers (dictionary) | `whiskerprops=dict(color='r')` |
| `flierprops` | Style of outlier points (dictionary) | `flierprops=dict(markeredgecolor='blue')` |
| `medianprops` | Style of the median line (dictionary) | `medianprops=dict(color='green')` |
| `labels` | Names for each box when plotting multiple boxes | `labels=['Python', 'C++']` |

### Notes
- `patch_artist=True` is needed if you want to fill the box with color (via `boxprops=dict(facecolor=...)`).
- Increasing `whis` joins more points to the whiskers; a smaller `whis` marks more points as outliers.
- To make the plot horizontal, newer Matplotlib versions use `orientation='horizontal'`; older ones use `vert=False`.
- For labels, newer versions use `tick_labels=[...]`; older ones use `labels=[...]`.

## Your Practice Code: Single Box Plot

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40, 50, 60, 70, 120]

plt.boxplot(x,
            notch=False,
            orientation='vertical',
            widths=0.1,
            patch_artist=False,
            showmeans=True,
            whis=1,
            sym='g+',
            boxprops=dict(color='r'),
            capprops=dict(color='gold'),
            whiskerprops=dict(color='r'),
            flierprops=dict(markeredgecolor='blue'))

plt.show()
```

- Here `120` is far from the rest, so it appears as an **outlier**.
- `sym` and `flierprops` both style the outlier points, so they can overlap. Using just one of them is cleaner.

## Your Practice Code: Multiple Box Plots

Pass the datasets together as a **list of lists** to draw several boxes in one graph.

```python
import matplotlib.pyplot as plt

x = [10, 20, 30, 40, 50, 60, 70, 120]
y = [10, 30, 50, 70, 30, 80, 90, 60]
x1 = [x, y]

plt.boxplot(x1,
            notch=False,
            orientation='vertical',
            widths=0.1,
            patch_artist=False,
            showmeans=True,
            whis=1,
            sym='g+',
            boxprops=dict(color='r'),
            capprops=dict(color='gold'),
            whiskerprops=dict(color='r'),
            flierprops=dict(markeredgecolor='blue'))

plt.show()
```

- Plotting two datasets with two separate `plt.boxplot()` calls makes them overlap at the same position. Passing one list of lists keeps them side by side.
- Add names for the boxes with `labels=['Python', 'C++']` (or `tick_labels=` in newer versions). The labels must be given as a list.

## Quick Revision Checklist
- Box plot = min, Q1, median, Q3, max + outliers.
- Box = IQR, line inside = median, whiskers = spread, dots = outliers.
- `showmeans=True` adds the mean.
- Style parts with `boxprops`, `capprops`, `whiskerprops`, `flierprops`.
- For multiple boxes, pass `[data1, data2]` in one call.
- Don't forget `plt.show()`.

 
# Matplotlib Stack Plot (Area Plot) – Revision Notes

## What is a Stack Plot?
- A stack plot draws **multiple datasets stacked on top of each other** in one diagram, with the area under each line filled with color.
- Because it shows filled areas, it is also called an **Area plot** (specifically a stacked area plot).
- Useful to see how the **total** and the **share of each part** change across x values.
- Function: `plt.stackplot(x, y1, y2, y3, ...)`

## Basic Stack Plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
area1 = [2, 3, 2, 5, 4]
area2 = [2, 3, 2, 5, 4]

plt.stackplot(x, area1, area2)
plt.show()
```

> Rule: The number of values in `x` must equal the number of values in each area list.

## Parameters

| Parameter | What it does | Example |
|---|---|---|
| `x` | Common x values for all areas | `x = [1,2,3,4,5]` |
| `y1, y2, y3...` | Data for each area; they are stacked in the order given | `area1, area2, area3` |
| `labels` | Names for each area (pass a list, one name per area) | `labels=['area1','area2','area3']` |
| `colors` | Color of each area (pass a list, one color per area) | `colors=['r','g','m']` |
| `baseline` | Where the stacking starts (see below) | `baseline='zero'` |

### `baseline` options
- `'zero'` (default): stacking starts from y = 0, the standard stack plot.
- `'sym'`: symmetric around the zero line.
- `'wiggle'`: minimizes the sum of squared slopes (a flowing, streamgraph look).
- `'weighted_wiggle'`: like `wiggle`, but weighted by the size of each layer.

The video showed that changing the baseline moves the whole graph up or down relative to the zero line.

## Legend
`labels` alone does not show anything. You must call `plt.legend()`. Use `loc` to set the position.

```python
plt.legend(loc=2)   # loc = 1, 2, 3, 4 ... corner of the legend
```

## Title and Axis Labels

```python
plt.title('python')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
```

## Your Practice Code

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
area1 = [2, 3, 2, 5, 4]   # no. of values in x = no. of values in each area
area2 = [2, 3, 2, 5, 4]
area3 = [1, 3, 2, 4, 2]

l = ['area1', 'area2', 'area3']

plt.stackplot(x, area1, area2, area3,
              labels=l,
              colors=['r', 'g', 'm'],
              baseline='zero')

plt.title('python')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.legend(loc=2)
plt.show()
```

- Colors are applied in order: area1 is red, area2 is green, area3 is magenta.
- The y value at each x is the **sum** of all areas, so the top line shows the total.
- Optional: `grid()` can be added with `plt.grid()` to show grid lines.

## Quick Revision Checklist
- Stack plot = stacked filled areas for multiple datasets.
- `plt.stackplot(x, y1, y2, ...)`: each y list must be the same length as `x`.
- Use `labels` and `colors` as lists, one entry per area.
- Add `plt.legend(loc=...)` to display the labels.
- `baseline` changes where stacking starts (`'zero'`, `'sym'`, `'wiggle'`, `'weighted_wiggle'`).
- Don't forget `plt.show()`.

> Note: The source transcript was auto-generated and noisy (the plot was often transcribed as "step plot"), so these notes cover only the clearly identifiable concepts, plus your practice code.

# Matplotlib Step Plot – Revision Notes

## What is a Step Plot?
- A step plot connects data points with **horizontal and vertical lines**, so the graph looks like **stairs (steps)**. That is why it is called a step plot.
- Unlike a normal line plot (`plt.plot()`), which joins points with slanted lines, a step plot keeps the value constant until the next x value, then jumps.
- Commonly used in **communication and signal systems** (digital signals) and for data that changes in sudden jumps.
- Function: `plt.step(x, y, ...)`

## Basic Step Plot

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 2, 3, 5, 4]

plt.step(x, y)
plt.show()
```

- You need two parameters: `x` and `y`.
- Changing the y values changes the height of the steps.

## Parameters

| Parameter | What it does | Example |
|---|---|---|
| `color` | Color of the step line | `color='r'` |
| `marker` | Marks the actual data points on the line | `marker='o'` |
| `ms` (`markersize`) | Size of the marker | `ms=10` |
| `mfc` (`markerfacecolor`) | Fill color of the marker | `mfc='g'` |
| `label` | Name for the legend (shows only after `plt.legend()`) | `label='Python'` |
| `where` | Where the step happens: `'pre'` (default), `'post'`, `'mid'` | `where='post'` |

> `where` was not clearly covered in the video; it is a standard Matplotlib option added here for completeness.

## Extras for a Cleaner Graph

```python
plt.title('python')       # heading
plt.xlabel('x-axis')      # x-axis name
plt.ylabel('y-axis')      # y-axis name
plt.grid()                # grid lines make the steps easier to read
plt.legend(loc=2)         # shows labels; loc sets the corner (1, 2, 3, 4...)
```

- Without `plt.legend()`, the `label` will not appear.
- Changing `loc` moves the legend to a different corner.

## Your Practice Code

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [2, 2, 3, 5, 4]

plt.step(x, y,
         color='r',        # red line
         marker='o',       # circle markers on the points
         ms=10,            # marker size
         mfc='g',          # green marker fill
         label='Python')

plt.title('python')
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.grid()
plt.legend(loc=2)
plt.show()
```

## Step Plot vs Line Plot

| | Line Plot | Step Plot |
|---|---|---|
| Function | `plt.plot()` | `plt.step()` |
| Connection | Slanted straight lines | Horizontal + vertical lines (stairs) |
| Best for | Smooth trends | Sudden changes, digital signals |

## Quick Revision Checklist
- Step plot = stair-like graph, `plt.step(x, y)`.
- Style it with `color`, `marker`, `ms`, `mfc`.
- Add `label` + `plt.legend(loc=...)` to show the legend.
- Add `plt.title()`, `plt.xlabel()`, `plt.ylabel()`, and `plt.grid()` for readability.
- Don't forget `plt.show()`.

 # Matplotlib fill_between – Revision Notes

## What is fill_between?
- `plt.fill_between()` **fills the area between two curves** (or between a curve and a baseline) with color.
- Used to highlight a **particular region** of a plot, such as the area under a line between two x values.
- Function: `plt.fill_between(x, y1, y2=0, ...)`

## Basic Syntax

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [1, 2, 3, 4, 5]

plt.plot(x, y, color='r')
plt.fill_between(x, y)      # fills the area between the line and the x-axis (y2 = 0)
plt.show()
```

- If only `y1` is given, the area is filled between that line and the **baseline (y = 0)**.
- If both `y1` and `y2` are given, the area between those two lines is filled.

## Fill Between Two Lines

```python
plt.fill_between(x=[2, 4], y1=2, y2=4)   # area between y = 2 and y = 4, for x from 2 to 4
```

## Parameters

| Parameter | What it does | Example |
|---|---|---|
| `x` | x values (the horizontal range) | `x` |
| `y1` | First boundary (line) | `y1=y` |
| `y2` | Second boundary (default is 0) | `y2=2` |
| `color` | Fill color | `color='g'` |
| `alpha` | Transparency, from 0 (invisible) to 1 (solid) | `alpha=0.5` |
| `where` | Fills only where the condition is `True` (restricts the region) | `where=(x>=2) & (x<=4)` |

## The `where` Parameter (Important)
- `where` fills only the part of the plot that satisfies a condition, e.g. only for x between 2 and 4.
- Use `&` (and) / `|` (or) to combine conditions, and wrap each condition in brackets.
- **`x` must be a NumPy array, not a normal list.** Comparisons like `x >= 2` work element by element only on arrays; on a list they raise an error.

```python
import numpy as np

x = np.array([1, 2, 3, 4, 5])     # NumPy array, not a list
```

## Your Practice Code

```python
import matplotlib.pyplot as plt
import numpy as np

x = np.array([1, 2, 3, 4, 5])
y = np.array([1, 2, 3, 4, 5])

plt.plot(x, y, color='r')

# plt.fill_between(x=[2, 4], y1=2, y2=4)   # alternative: fill between two fixed lines

plt.fill_between(x, y,
                 color='g',
                 where=(x >= 2) & (x <= 4),   # only fill for x from 2 to 4
                 alpha=0.5)                   # 50% transparent

plt.title("Python")
plt.xlabel('x-axis')
plt.ylabel('y-axis')
plt.show()
```

- The red line is the plot, and the green area is filled below it only where x is between 2 and 4.
- Changing `alpha` makes the fill lighter or darker.

## Quick Revision Checklist
- `fill_between` colors the area between two curves, or a curve and y = 0.
- `color` sets the fill color, `alpha` sets transparency.
- `where` fills only a selected region; use `&` / `|` for multiple conditions.
- For `where` conditions, use NumPy arrays (`np.array`), not lists.
- Draw the line first with `plt.plot()`, then add `fill_between`.
- Don't forget `plt.show()`.

# Matplotlib Subplot – Revision Notes

## What is a Subplot?
- A subplot lets you draw **multiple plots in a single figure (window)**, arranged in a grid of rows and columns.
- Useful for **comparing** different plots side by side, e.g. a line plot, a pie chart, and a bar chart together.
- Function: `plt.subplot(rows, columns, position)`

## Syntax

```python
plt.subplot(nrows, ncols, index)
```

| Argument | Meaning |
|---|---|
| `nrows` | Number of rows in the grid |
| `ncols` | Number of columns in the grid |
| `index` | Position of the current plot in the grid (starts from **1**) |

## How Positions Are Numbered
Positions are counted **row by row, from left to right, starting at 1**. For `plt.subplot(2, 2, ...)`:

| | Column 1 | Column 2 |
|---|---|---|
| **Row 1** | 1 | 2 |
| **Row 2** | 3 | 4 |

- A `(2, 2)` grid gives 4 plots.
- Changing the position number moves the plot to that box in the grid.

## How It Works
1. Call `plt.subplot(r, c, i)` to select a box in the grid.
2. Draw your plot right after it (`plt.plot()`, `plt.pie()`, `plt.bar()`, etc.).
3. Repeat for each box, then call `plt.show()` **once** at the end.

> If you plot everything without `subplot`, later plots overwrite or overlap the earlier ones.

## Your Practice Code

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4]
y = [1, 2, 3, 4]

plt.subplot(2, 2, 1)                 # box 1: line plot
plt.plot(x, y, color='r')

plt.subplot(2, 2, 2)                 # box 2: pie chart
plt.pie([1], colors='r')

x1 = [10, 20, 30, 40]
plt.subplot(2, 2, 3)                 # box 3: pie chart
plt.pie(x)

x2 = ['a', 's', 'd', 'f']
y2 = [10, 20, 30, 40]
plt.subplot(2, 2, 4)                 # box 4: bar chart
plt.bar(x2, y2)

plt.show()
```

### Small notes on the code
- In box 3, `plt.pie(x)` uses `x = [1, 2, 3, 4]`. You defined `x1 = [10, 20, 30, 40]` but never used it. If you meant to plot `x1`, write `plt.pie(x1)`.
- Each subplot is independent, so you can mix chart types (line, pie, bar) in one figure.

## Extras (not from the video)
- `plt.tight_layout()` before `plt.show()` stops titles and labels from overlapping between subplots.
- `plt.subplots(2, 2)` is another way to create the grid at once, and returns the figure and an array of axes.

## Quick Revision Checklist
- `plt.subplot(rows, cols, position)` selects a box in the grid.
- Positions start at 1 and go row by row, left to right.
- Draw the plot right after each `subplot` call.
- Use one `plt.show()` at the end.
- Great for comparing different plots in a single figure.

> Note: The source transcript was auto-generated and noisy, so these notes cover only the clearly identifiable concepts, plus your practice code.