import torch
from torch.utils.data import DataLoader, random_split
from torchvision import datasets
from torchvision.models import ResNet18_Weights

weights = ResNet18_Weights.IMAGENET1K_V1
prep = weights.transforms(crop_size=160, resize_size=160)
full = datasets.EuroSAT("data", download=True, transform=prep)
# 2,700 to fit, 2,700 to choose on, 2,700 to test once, 18,900 held back
train_set, val_set, test_set, held_back = random_split(full, [2_700, 2_700, 2_700, 18_900], generator=torch.Generator().manual_seed(42))

train_loader = DataLoader(train_set, batch_size=32, shuffle=True, generator=torch.Generator().manual_seed(42))
val_loader = DataLoader(val_set, batch_size=100)
test_loader = DataLoader(test_set, batch_size=100)

if __name__ == "__main__":
    print(len(train_set), len(val_set), len(test_set), len(held_back))
    print(len(train_loader), len(val_loader), len(test_loader))
