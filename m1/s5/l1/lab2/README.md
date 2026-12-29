# Lab 2: Report With f-strings, and the Method Call That Did Nothing

From [Working With Strings](https://themadsaiyantist.com/curriculum/m1/s5/l1), Lesson 1.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `raw = "  accuracy = 0.9234  "`, split on `"="`, strip both halves, and bind them to a name and a value. Convert the value to a float and print one f-string report line showing it to two decimals and, on the same line, as a percentage to one decimal.

Then show that formatting is display only: print the raw float again after the formatted line and add a comment stating whether the stored value changed.

Finally, take `text = "  Cat\n"` and call `text.strip()` on a line by itself, then print `repr(text)`. Then do it properly with a reassignment and print `repr(text)` again. Add a comment explaining why the first attempt raised nothing and changed nothing. Finish by building `"bat"` out of `"cat"` without assigning to any character position.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
