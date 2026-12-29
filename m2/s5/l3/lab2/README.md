# Lab 2: Days on Market From Day-First Dates

From [Categorical, String and Datetime Data](https://themadsaiyantist.com/curriculum/m2/s5/l3), Lesson 2.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

The same partner writes its listing dates day first, `DD/MM/YYYY`, and two of them are not dates:

```python
import pandas as pd

dates = pd.Series(["03/02/2024", "17/02/2024", "", "TBD", "28/12/2023", "05/01/2024"])
```

(a) Print how many values are missing before parsing. Parse the dates in their real layout, turning anything that cannot be parsed into `NaT`, print how many are missing after, and print the raw values that failed.

(b) Print the day name of every parsed date.

(c) Measure days on market from the fixed date 2024-03-01, and print the numbers. Then print how many listings went up in 2024 and how many have been on the market for more than 30 days.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
