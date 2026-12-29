from huggingface_hub.utils import logging as hub_logging
from transformers import logging
logging.set_verbosity_error()
logging.disable_progress_bar()
hub_logging.set_verbosity_error()

import torch
from torch import nn
from encoder import tokenizer, load, labels, batches, pooled
from text import train, val, test, intents
from image_loop import loss_fn

def build():
    model = load()             # pretrained, in evaluation mode
    torch.manual_seed(42)      # the head and every dropout draw
    head = nn.Linear(256, 77)  # 256 features in, a logit per intent
    return model, head

def train_epoch(model, head, optimizer, generator, scheduler=None, df=train):
    model.train()              # dropout on
    total = 0.0
    for batch, y in batches(df, 32, generator):
        loss = loss_fn(head(pooled(model, batch)), y)
        loss.backward()
        optimizer.step()
        optimizer.zero_grad()
        if scheduler is not None:
            scheduler.step()   # once per batch
        total += loss.item() * len(y)
    return total / len(df)     # mean training loss

def evaluate(model, head, df):
    model.eval()               # dropout off
    correct = 0
    with torch.no_grad():
        for batch, y in batches(df, 250):
            correct += (head(pooled(model, batch)).argmax(dim=1) == y).sum().item()
    return correct / len(df)
