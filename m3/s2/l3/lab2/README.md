# Lab 2: A Smaller Pipeline, Refitted

From [Pipelines, ColumnTransformer and Leakage-Safe Imputation](https://themadsaiyantist.com/curriculum/m3/s2/l3), Lesson 3.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `small_pipeline.py`, split six columns, `area_sqm`, `year_built`, `neighborhood`, `property_type`, `condition` and `distance_km`, with `price`, using `test_size=0.2` and `random_state=42`.

Build a pipeline with `make_pipeline` from a `ColumnTransformer` and a `LinearRegression`. The `ColumnTransformer` has three groups:

- `gaps` fills `area_sqm` and `year_built` with their medians and adds their indicators.
- `cat` one-hot encodes `neighborhood` and `property_type` into dense columns.
- `cond` encodes `condition` from poor to excellent.

`remainder` passes `distance_km` through unchanged. Print the names `make_pipeline` gave the two steps.

Then, in this order:

- Fit on the training rows. Print how many columns the model receives, with the first and the last of their names, then the test MAE in whole units with R² to three decimals.
- Print the medians the fitted `gaps` group learned.
- Refit the pipeline on the second half of the training rows, and print what the group learned beside those rows' own medians.
- Refit on all the training rows, and print the group's medians once more.
- Try to price the test rows from a table without `distance_km`, printing the message.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
