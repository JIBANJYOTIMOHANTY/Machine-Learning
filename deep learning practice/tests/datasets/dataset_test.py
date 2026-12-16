
from src.datasets.dataset import create_dataloaders

train_loader, val_loader = create_dataloaders(batch_size=16)

print("Training samples:", len(train_loader.dataset))
print("Validation samples:", len(val_loader.dataset))

print("Training batches:", len(train_loader))
print("Validation batches:", len(val_loader))

for inputs, labels in train_loader:
    print("Input shape:", inputs.shape)
    print("Labels shape:", labels.shape)
    break
