# Lab 2: The Neuron Trained, in Both Forms

From [Classification - Logits and Cross-Entropy](https://themadsaiyantist.com/curriculum/m4/s3/l2), Lesson 4.3.2 of the free [Machine Learning Bootcamp](https://themadsaiyantist.com). The lesson teaches everything this lab uses, so read it first.

## The task

In `neuron_trained.py`, train the seeded `nn.Linear(19, 1)` with `nn.BCEWithLogitsLoss` at a learning rate of 0.1 for 300 epochs, with the validation pass under both switches. At epochs 1, 100 and 300, print the training loss, the validation loss and the AUC. Print the probabilities' smallest, largest and mean to three decimals. Then, for each of the thresholds 0.5, 0.3 and 0.2, print the listings called sold, the sales among them, the accuracy and the confusion matrix's four counts.

Then write the same neuron as two logits: `nn.Linear(19, 2)` under the same seed, with `nn.CrossEntropyLoss` on `int64` class indices, trained the same way. At the same epochs, print the two losses, the AUC of the softmax's second column and how many listings `argmax` calls sold. Print whether `argmax` and the second column at 0.5 agree on every validation row, and the confusion matrix of the `argmax` calls. Finish by training the one-logit neuron again for 3,000 epochs, printing its line at epochs 1,000 and 3,000. Set its last AUC beside `LogisticRegression`'s 0.665 in a comment.

## The solution

The files here are the lesson's solution, run on Python 3.12.8. Try the task yourself first, then compare. From this folder:

```bash
python step1.py
```
