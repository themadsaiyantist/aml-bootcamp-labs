# Lab 2: The Distance Model's Curve, Read Against the Baseline

From [Train and Validation Discipline, and the Loss Curve](https://themadsaiyantist.com/curriculum/m4/s2/l3), Lesson 4.2.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `distance_curve.py`, price the listings by their distance from the center, all 3,000, with Lab 1's split and standardization. Work in this order:

- Print the fit rows' two numbers and the baseline.
- Run the module loop for 200 epochs, collecting both losses as floats, and print them at epochs 1, 10, 20, 50 and 200.
- Print the epoch of the lowest validation loss with its value.
- Print the first epoch at which the validation loss fell below the baseline, with how many epochs sit below it.
- Print whether the validation loss is below the training loss at every epoch.
- Draw both curves on one log-scaled Axes with a dashed horizontal line at the baseline, all three labelled, and save it as `distance_curve.png`. Print how many lines the Axes holds, how many points the validation line has and the epoch of its lowest point.
- Score the test rows once with MAE and R².
- Print the weight per kilometer and the intercept beside `LinearRegression`'s on the same fit rows, to the unit. Then print the library fit's test MAE and R², and the test rows' mean price beside the fit rows'.
- Say in a comment what the baseline, the R² and the two curves agree on.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
