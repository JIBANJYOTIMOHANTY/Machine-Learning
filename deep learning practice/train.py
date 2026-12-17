
import torch
from torch import nn
import torch.optim as optim

from src.datasets.dataset import create_dataloaders
from src.models.ann import SimpleANN


# 1. Load training and validation data
train_loader, val_loader = create_dataloaders(batch_size=16)

# 2. Initialize model, loss and optimizer
model = SimpleANN()
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)


# 3. Train for 5 epochs
epochs = 5

for epoch in range(epochs):

    # -------- Training phase --------
    model.train()

    train_loss_sum = 0.0
    train_correct = 0
    train_samples = 0

    for inputs, labels in train_loader:

        optimizer.zero_grad()

        outputs = model(inputs)

        loss = criterion(outputs, labels)

        loss.backward()
        optimizer.step()

        batch_size = labels.size(0)

        train_loss_sum += loss.item() * batch_size

        predictions = torch.argmax(outputs, dim=1)

        train_correct += (predictions == labels).sum().item()
        train_samples += batch_size

    train_loss = train_loss_sum / train_samples
    train_accuracy = train_correct / train_samples


    # -------- Validation phase --------
    model.eval()

    val_loss_sum = 0.0
    val_correct = 0
    val_samples = 0

    with torch.no_grad():

        for inputs, labels in val_loader:

            outputs = model(inputs)

            loss = criterion(outputs, labels)

            batch_size = labels.size(0)

            val_loss_sum += loss.item() * batch_size

            predictions = torch.argmax(outputs, dim=1)

            val_correct += (predictions == labels).sum().item()
            val_samples += batch_size

    val_loss = val_loss_sum / val_samples
    val_accuracy = val_correct / val_samples

    print(
        f"Epoch [{epoch + 1}/{epochs}] "
        f"Train Loss: {train_loss:.4f} "
        f"Train Accuracy: {train_accuracy:.4f} "
        f"Val Loss: {val_loss:.4f} "
        f"Val Accuracy: {val_accuracy:.4f }"
    )
