# Lab 2: Build a Typed Table, Then Round-Trip It Through JSON

From [Parsing Structured Text - CSV and JSON](https://themadsaiyantist.com/curriculum/m1/s5/l3), Lesson 1.5.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Create `iris.csv` with the header `id,label,length` and three data rows. Write a loader that reads the header separately, then builds a list of record dictionaries in which `id` is an int and `length` is a float. Print the label of the row with the largest length.

Then write that list of records to `iris.json` with the `json` module, read it back, and print whether the reloaded data equals what you wrote.

Finally, turn the same records into a JSON **string** rather than a file, and print the type of what you got back. Add a comment naming which pair of functions works on files and which on strings.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
