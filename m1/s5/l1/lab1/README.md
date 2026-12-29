# Lab 1: Normalize Labels, Then Split a Row Apart

From [Working With Strings](https://themadsaiyantist.com/curriculum/m1/s5/l1), Lesson 1.5.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `labels = ["  Cat ", "DOG\n", "Bird", "cat"]`, build a new list `clean` where each label is stripped of surrounding whitespace and lowercased, print it, and report how many entries equal `"cat"` afterwards. Print `labels` again to show the originals survived.

Then, given `row = "1, cat , 0.91 "`, split it on commas into fields and print the raw result with `repr` so the leftover spaces are visible. Strip each field, print the cleaned list, then rejoin the cleaned fields with a single comma and no spaces and print the tidy line.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
