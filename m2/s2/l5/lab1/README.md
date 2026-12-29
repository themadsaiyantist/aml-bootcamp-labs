# Lab 1: Summarize the Prices, Then Each Source and Each Listing

From [Aggregation and the `axis` Argument](https://themadsaiyantist.com/curriculum/m2/s2/l5), Lesson 2.2.5 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Seven sale prices, in thousands, are `[305, 248, 410, 200, 265, 342, 289]`. Print:

- their total, mean and median
- their 25th and 75th percentiles and standard deviation
- the position and the value of the cheapest listing

Then take five listings' estimates from an agent, the tax office and an online service, in thousands:

```python
import numpy as np

est5 = np.array([[280, 255, 300],
                 [350, 310, 372],
                 [199, 180, 215],
                 [460, 400, 480],
                 [315, 290, 330]])
```

Before running anything, write in a comment the shape you expect for each source's mean estimate and for each listing's mean estimate. Print both, then use `argmax` on the right one to print the full row of the listing with the highest mean estimate.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
