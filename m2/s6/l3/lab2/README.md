# Lab 2: Four Joins, One Audit, One Guard

From [Combining Datasets - Concat and Merge](https://themadsaiyantist.com/curriculum/m2/s6/l3), Lesson 2.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start another script that loads and cleans `housing.csv` and loads `regions.csv` as the Theory does.

1. Merge the listings with the raw lookup once per join type, and print for each the row count and the number of distinct neighborhoods in the result.
2. Run the left merge with `validate="many_to_one"` inside a `try`, and print only the first line of the error message.
3. Deduplicate the lookup keeping the last Riverside row, 3.7 kilometers, with the decision written in a comment. Merge with `how="outer"`, `validate="many_to_one"` and `indicator=True`, and print the indicator counts and the neighborhoods marked `left_only`.
4. Print the mean `distance_to_center_km` per region from the guarded merge and from the raw left merge, rounded to two decimals, and explain the difference for Central in a comment.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
