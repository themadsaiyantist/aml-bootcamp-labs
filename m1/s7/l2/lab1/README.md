# Lab 1: Four Modules, No Loops of Your Own

From [The Standard Library, the Main Guard, and Entry Points](https://themadsaiyantist.com/curriculum/m1/s7/l2), Lesson 1.7.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Given `samples = [9.0, 7.5, 8.0, 10.0, 6.5]`, use `statistics` to print the mean and the median, and `math` to print the square root of the mean. Write no manual averaging loop.

Then take `config = {"learning_rate": 0.01, "epochs": 10}`, turn it into JSON **text** with the string form of the `json` call, print that text, parse it back, and print one value out of the restored dict.

Finally write `scores.csv` with the `csv` module: a header row `model,accuracy` and two data rows. Then read the whole file back and print the rows as a list. Add a comment naming the type every value comes back as, and say which earlier lesson made that same point about a field read from a file.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
