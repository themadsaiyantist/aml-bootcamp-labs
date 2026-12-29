# Lab 1: An Agent's Export, Read Right

From [Reading and Writing Data - Including From a Query](https://themadsaiyantist.com/curriculum/m2/s4/l3), Lesson 2.4.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

An estate agent sends `agent_export.csv`. Create it with exactly these four lines:

- the header `listing_ref;price;area_sqm;rooms`
- `00417;299000;76.5;3`
- `00418;315000;-;4`
- `01022;188000;54.0;2`

The agent marks a missing area with `-`, and a listing reference is a code whose leading zeros matter.

In `agent_lab.py`:

- Read the file with no options and print the shape.
- Read it with only the right separator and print the dtypes and the table. Say in a comment what is still wrong with two of the columns.
- Read it in one call that fixes everything, and print the dtypes and the table again.
- Finally, read `housing.json` and `housing.xlsx` and print whether each equals `housing.csv` read with `read_csv`. Print the names of the workbook's sheets.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
