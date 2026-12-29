import torch
from torch import nn
from torchvision import models
from sat import weights, train_loader, val_loader
from image_loop import accuracy, train_epoch

pretrained = models.resnet18(weights=weights).state_dict()
WATCHED = ("conv1.weight", "layer1.0.conv1.weight", "layer4.1.conv2.weight")

def build(warm=False):
    model = models.resnet18(weights=weights)
    torch.manual_seed(42)
    model.fc = nn.Linear(512, 10)
    if warm:
        model.fc.load_state_dict(torch.load("head.pt", weights_only=True))
    return model

def moved(model):
    now = model.state_dict()
    return [round(((now[n] - pretrained[n]).norm() / pretrained[n].norm()).item(), 4) for n in WATCHED]

def run(model, optimizer, epochs=3):
    for epoch in range(1, epochs + 1):
        loss = train_epoch(model, optimizer, train_loader)
        print(epoch, f"{loss:.4f}", f"{accuracy(model, val_loader):.4f}")
    print(moved(model))
