import re
from collections import Counter
from pathlib import Path
import pandas as pd
import torch
from torch.utils.data import DataLoader, TensorDataset

URL = "https://raw.githubusercontent.com/PolyAI-LDN/task-specific-datasets/master/banking_data/"
FOLDER = Path("data/banking77")
MAX_LEN = 48

def frame(name):
    path = FOLDER / f"{name}.csv"
    if not path.exists():
        FOLDER.mkdir(parents=True, exist_ok=True)
        pd.read_csv(URL + f"{name}.csv").to_csv(path, index=False)
    return pd.read_csv(path)

def tokenize(text):
    return re.findall(r"\w+|[^\w\s]", text.lower())

pool, test = frame("train"), frame("test")
val = pool.sample(n=2_000, random_state=42)
train = pool.drop(val.index)
intents = sorted(pool["category"].unique())
counts = Counter(t for text in train["text"] for t in tokenize(text))
vocab = {"<pad>": 0, "<unk>": 1}
for token, n in counts.most_common():
    vocab[token] = len(vocab)

def encode(text):
    ids = [vocab.get(t, 1) for t in tokenize(text)][:MAX_LEN]
    return ids + [0] * (MAX_LEN - len(ids))

def tensors(df):
    x = torch.tensor([encode(text) for text in df["text"]])
    y = torch.tensor([intents.index(c) for c in df["category"]])
    return x, y

train_set = TensorDataset(*tensors(train))
val_set = TensorDataset(*tensors(val))
test_set = TensorDataset(*tensors(test))
order = torch.Generator().manual_seed(42)
train_loader = DataLoader(train_set, batch_size=32, shuffle=True, generator=order)
val_loader = DataLoader(val_set, batch_size=250)
test_loader = DataLoader(test_set, batch_size=250)
