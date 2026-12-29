# Lab 1: Write It, Append to It, Then Wipe It

From [Reading and Writing Files Safely](https://themadsaiyantist.com/curriculum/m1/s5/l2), Lesson 1.5.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Using a `with` block in `"w"` mode with explicit UTF-8 encoding, write the three lines `"setosa"`, `"versicolor"` and `"virginica"` to `labels.txt`, each on its own line. Reopen the file for reading and print each line stripped of its newline.

Then open the same file in `"a"` mode and add one more label. Read it back and print how many lines it now holds, to show the original three survived.

Finally, open the file in `"w"` mode one more time and write nothing at all inside the block. Read it back and print the line count again. Add a comment stating what emptied the file, given that no `.write` call was made.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
