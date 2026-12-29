# Lab 2: Read a File Line by Line, Then Write a Cleaned Copy

From [Reading and Writing Files Safely](https://themadsaiyantist.com/curriculum/m1/s5/l2), Lesson 1.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

First create `raw.txt` with a `with` block, giving it several lines of which at least two are blank and at least one has surrounding whitespace.

Then open it for reading, iterate it one line at a time, strip each line, skip the empty ones, and count what remains. Print the count.

Then, in a second pass, write a cleaned copy to `clean.txt` in which every non-empty line is stripped and uppercased. Read `clean.txt` back and print its contents as a list so the newlines are visible.

Finally, write two values to `joined.txt` with two separate `.write` calls and no `"\n"` anywhere, read it back with `.readlines()`, and print the result. Add a comment saying how many lines you asked for and how many you got.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
