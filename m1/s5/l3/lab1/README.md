# Lab 1: Parse One Line, Then a Whole Headerless File

From [Parsing Structured Text - CSV and JSON](https://themadsaiyantist.com/curriculum/m1/s5/l3), Lesson 1.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `raw = " 7 , virginica , 6.3 \n"`, parse it with strip-split-strip into a clean list of three field strings. Then cast them into an `id` as an int, a `label` as a string, and a `length` as a float. Print the three typed values and the types of the two you cast.

Then create `points.csv` holding the three lines `1,2`, `3,4` and `5,6`, with no header. Read it back, build a list of `(x, y)` tuples of integers, and print the list together with the sum of every `y`.

Finally, print what `'1,"Smith, Ada",5.1'.split(",")` returns and add a comment stating how many fields you expected and how many you got.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
