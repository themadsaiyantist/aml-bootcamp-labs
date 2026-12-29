import torch
from torch import nn
from blocks import conv_block

def cnn():
    torch.manual_seed(42)
    return nn.Sequential(conv_block(1, 16), conv_block(16, 32), nn.Flatten(), nn.Linear(32 * 7 * 7, 10))
