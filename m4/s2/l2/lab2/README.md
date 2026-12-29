# Lab 2: A Neuron Class on the Distance

From [nn.Module and optim - the Honest Refactor](https://themadsaiyantist.com/curriculum/m4/s2/l2), Lesson 4.2.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `distance_neuron.py`, on the 2,875 listings with an area, build float32 tensors of `distance_km` and `price`, standardize the distance, and build `X` and `y` of shape `(2875, 1)`. Write `Neuron`, a subclass of `nn.Module` holding one `nn.Linear(1, 1)`. Seed with 42, create the model, build `torch.optim.SGD` at 0.1, and print the names of the model's parameters. Call `optimizer.step()` once before any `backward()` and print the weight to four decimals. Then take one real step:

- Compute the loss and call `backward()`.
- Keep a detached clone of the weight and of its gradient.
- Call `step()`.
- Print whether the weight equals the clone's `add(grad, alpha=-0.1)` under `torch.equal`, and whether it is `allclose` to the clone minus `0.1 * grad`.
- Print the gradient still in `.grad` to five significant digits, call `zero_grad()`, and print `.grad`.

Then create a fresh seeded `Neuron` and run the module loop for 100 epochs. Print the loss at epochs 1, 20, 40 and 100 and then the fitted parameters to two decimals. Check the parameters against `np.linalg.lstsq` with `np.allclose` at `rtol=1e-4`, and read the weight back per kilometer.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
