# Lab 2: Price Three Listings, Then Compare Profiles by Angle

From [Vectors and the Dot Product](https://themadsaiyantist.com/curriculum/m2/s3/l1), Lesson 2.3.1 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

Using the three vectors from Lab Exercise 1, the same `w` and the bias `b = 50000`, print each listing's predicted price from one loop. Then show with two predictions that one more room changes the third listing's price by the rooms weight.

Next, take the standardized profile `p = np.array([1, 2, 2])` and compare it with `[2, 2, 0]`, `[2, 1, -2]` and `[0, -1, -1]`. For each, print:

- the dot product
- the cosine rounded to 3 places
- the angle in degrees rounded to 1 place
- a label, `same way`, `perpendicular` or `apart`, chosen from the sign of the dot product

Finally, compute the cosine between the first listing's vector and three times that vector. Print the cosine, then its comparison with `1.0` by `==`, then its comparison by `np.isclose`.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
python step2.py
python step3.py
```
