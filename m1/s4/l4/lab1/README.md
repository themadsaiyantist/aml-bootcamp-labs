# Lab 1: Navigate Nested Data, Then Compress the Loop

From [Nesting, Comprehensions, and Choosing a Structure](https://themadsaiyantist.com/curriculum/m1/s4/l4), Lesson 1.4.4 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start from this list of row-dictionaries.

```python
records = [
    {"id": 1, "label": "cat", "score": 0.91, "history": [0.2]},
    {"id": 2, "label": "dog", "score": 0.84, "history": [0.4, 0.6]},
    {"id": 3, "label": "cat", "score": 0.77, "history": []},
]
```

Print the label of the first row and the score of the last row. Append `0.5` to the `"history"` list of the second row and print that row. Then add a commented line that would fail because it uses the wrong bracket for its level, and name the error.

Then build a list of every score using a plain `for` loop with `append`, and build the identical list again as a list comprehension. Print both and confirm in a comment that they match. Finally build a list of every label uppercased, using a comprehension.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
