# Lab 2: Dedup, Then Shared, Missing and Combined

From [Dictionaries and Sets - Lookup, Uniqueness, and Membership](https://themadsaiyantist.com/curriculum/m1/s4/l3), Lesson 1.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `tags = ["nlp", "cv", "nlp", "rl", "cv", "nlp"]`, print the number of distinct tags and a sorted list of them, with a comment saying why the sorted list, not the raw set, belongs in a report. Then build an empty set the correct way, add `"audio"` to it twice, and print it with its length, including a commented line showing the wrong way and what that expression actually builds.

Then, given `train_tokens = ["the", "cat", "sat", "the", "mat"]` and `test_tokens = ["the", "dog", "ran", "fast", "the"]`, build each vocabulary as a set and print:

- the shared tokens
- the test tokens never seen in training
- the training tokens the test split never exercises
- the size of the combined vocabulary

Pass every set through `sorted()` so the output is stable. Finally show the operator form refusing a list on the right as a commented line with the error it raises, then do the same operation with the method form.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
