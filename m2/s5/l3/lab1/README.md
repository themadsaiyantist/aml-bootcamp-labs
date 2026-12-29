# Lab 1: Clean a Partner's Labels Into Categories

From [Categorical, String and Datetime Data](https://themadsaiyantist.com/curriculum/m2/s5/l3), Lesson 2.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

A partner agency typed its labels by hand. Start from this frame:

```python
import pandas as pd

partner = pd.DataFrame({
    "neighborhood": ["Lakeview", " lakeview", "EASTGATE", "Eastgate ", "Hillcrest", None],
    "condition": ["good", "Excellent", "fair", " good", "poor", "GOOD"],
})
```

(a) Print the counts of `neighborhood` with the missing value shown. Normalize the column to title case with no spaces at either end and assign it back. Print the counts again.

(b) Print three counts: the listings whose neighborhood contains `"gate"`, the named listings whose neighborhood does not, and the listings with no neighborhood. The three must add up to 6.

(c) Normalize `condition` to lowercase with no spaces at either end. Cast it to the ordered grade poor < fair < good < excellent, and print the missing count before and after the cast. Then print how many listings are in better than fair condition.

(d) On `housing.csv`, print the memory of the `condition` column as text and as a category.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
