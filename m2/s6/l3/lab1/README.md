# Lab 1: Three Exports and a Neighborhood Column

From [Combining Datasets - Concat and Merge](https://themadsaiyantist.com/curriculum/m2/s6/l3), Lesson 2.6.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Start a new script in this folder.

1. Build three exports in code, `jan`, `feb` and `mar`. Each holds two listings with a `neighborhood` and a `price`, and each is numbered from 0. Stack them with `keys=["jan", "feb", "mar"]`, print the stack, and print February's rows reached by its key.
2. An April export arrives with the column spelled `Price`. Stack all four with `ignore_index=True`, and print the columns and the number of missing values in each.
3. Load and clean `housing.csv` as the Theory does. Compute each neighborhood's mean area, rounded to one decimal. Merge it onto the listings so that the listing's own `area_sqm` keeps its name and the new column is `area_sqm_nb_mean`. Print the first three rows of `neighborhood`, `area_sqm` and `area_sqm_nb_mean`, and the shape of the result.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
