# Lab 2: Rows, Columns and Bands

From [Apply and Element-wise Transformation](https://themadsaiyantist.com/curriculum/m2/s6/l1), Lesson 2.6.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start another script with the same opening block.

1. Write `price_flag(row)`, returning `"incomplete"` when the price or the area is missing, `"expensive"` when the price per square meter is above 3,000, and `"normal"` otherwise. Apply it across the rows and print the counts. Then build the same labels with `np.select` and print whether every label agrees.
2. With `apply` and the default axis, print the median of `price`, `area_sqm` and `rooms`.
3. Bin `area_sqm` with `pd.cut` at the edges 40, 80, 120 and 160, labeled `small`, `medium` and `large`. Print the counts, the number of missing values, and the sorted areas that fell outside every band.
4. Split `area_sqm` into three equal-count bands with `pd.qcut`, labeled `low`, `mid` and `high`, and print the counts.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
