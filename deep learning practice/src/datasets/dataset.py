
import torch
from torch.utils.data import TensorDataset, DataLoader, random_split


def create_dataloaders(batch_size=16):

    # 1. Set random seed for reproducibility
    torch.manual_seed(42)

    # 2. Generate features and labels
    X = torch.randn(100, 4)

    y = torch.zeros(100, dtype=torch.long)
    y[X[:, 0] > 0.5] = 1
    y[X[:, 0] < -0.5] = 2

    # 3. Create dataset
    dataset = TensorDataset(X, y)

    # 4. Split dataset
    train_size = int(0.8 * len(dataset))
    val_size = len(dataset) - train_size

    train_dataset, val_dataset = random_split(
        dataset,
        [train_size, val_size]
    )

    # 5. Create training DataLoader
    train_loader = DataLoader(
        train_dataset,
        batch_size=batch_size,
        shuffle=True
    )

    # 6. Create validation DataLoader
    val_loader = DataLoader(
        val_dataset,
        batch_size=batch_size,
        shuffle=False
    )

    return train_loader, val_loader
