import torch
from torch.utils.data import TensorDataset, random_split

X = torch.randn(100, 4)
y = torch.randint(0, 3, (100,))

dataset = TensorDataset(X, y)

train_dataset, val_dataset = random_split(dataset, [80, 20])

print("Original dataset:", len(dataset))
print("Training dataset:", len(train_dataset))
print("Validation dataset:", len(val_dataset))

print("Training sample:", train_dataset[0])