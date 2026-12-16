import torch
from torch.utils.data import TensorDataset, DataLoader

def create_loader(batch_size=16):

    # Generate 100 samples with 4 features each
    X = torch.randn(100, 4)

    # Generate 3 class labels: 0, 1, 2
    y = torch.zeros(100, dtype=torch.long)

    y[X[:, 0] > 0.5] = 1
    y[X[:, 0] < -0.5] = 2

    dataset = TensorDataset(X, y)
    
    dataLoader = DataLoader(
        dataset,
        batch_size,
        shuffle=True
    )

    return dataLoader
