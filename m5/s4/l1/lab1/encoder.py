import torch
from transformers import AutoModel, AutoTokenizer
from text import train, val, test, intents

NAME = "google/bert_uncased_L-4_H-256_A-4"
REVISION = "387825ce42dbb39b87911cdf8e383ee3b25184f8"
tokenizer = AutoTokenizer.from_pretrained(NAME, revision=REVISION)

def load():
    return AutoModel.from_pretrained(NAME, revision=REVISION)

def labels(df):
    return torch.tensor([intents.index(c) for c in df["category"]])

def batches(df, size, generator=None):
    texts, y = list(df["text"]), labels(df)
    if generator is None:
        order = torch.arange(len(texts))
    else:
        order = torch.randperm(len(texts), generator=generator)
    for i in range(0, len(texts), size):
        idx = order[i:i + size]
        batch = tokenizer([texts[j] for j in idx.tolist()], padding=True,
                          truncation=True, max_length=64, return_tensors="pt")
        yield batch, y[idx]

def pooled(model, batch):
    hidden = model(**batch).last_hidden_state
    real = batch["attention_mask"].unsqueeze(-1).float()
    return (hidden * real).sum(dim=1) / real.sum(dim=1)
