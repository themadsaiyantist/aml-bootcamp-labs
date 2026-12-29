# Lab 2: Eastgate's Gradient, and One Step

From [Derivatives and the Chain Rule - Computed by Hand](https://themadsaiyantist.com/curriculum/m4/s1/l3), Lesson 4.1.3 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Work in `eastgate_gradient.py` in this folder, on the Eastgate listings that have an area, 331 of them.

At `w = 4000`, take the first Eastgate listing through the chain rule link by link: prediction → residual → square. Print the product of the three slopes with the centered difference of that listing's squared residual beside it. Write `dmse_dw(w)` for all 331 listings and print it beside the centered difference at 4,000, then compute the `w` where it is zero from `np.sum(area * price) / np.sum(area ** 2)`, and print that value beside `lstsq`'s answer through the origin.

Write `mse2(w, b)` and `gradient(w, b)` for `price = w * area + b`. Print the gradient at `w = 4000, b = 50000` beside the two centered differences, each holding the other parameter still. Then print the gradient at the line `lstsq` fits with an intercept, and the result of `np.allclose` against zero with `atol=1e-6`.

Finally take one step from `w = 4000` under `price = w * area` with learning rates `1e-5` and `1e-4`, and print each landing and the loss before and after. Compute the one-step rate `1 / (2 * np.mean(area ** 2))` and show where it lands. Say in a comment which rate overshot and how you know without looking at the landing.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python eastgate_gradient.py
```
