from src.models.ann import SimpleANN
from src.datasets.dataset import create_loader
import torch
from torch import nn
import torch.optim as optim

# 1. Create model
model = SimpleANN()

# 2. Create loss function
criterion = nn.CrossEntropyLoss()

# 3. Create optimizer
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 4. Load data
dataloader = create_loader(batch_size=16)

# 5. Training loop
for epoch in range(5):

    total_loss = 0.0

    for inputs, labels in dataloader:

        # Clear previous gradients
        optimizer.zero_grad()

        # Forward propagation
        outputs = model(inputs)

        # Calculate loss
        loss = criterion(outputs, labels)

        # Backpropagation
        loss.backward()

        # Update model weights
        optimizer.step()

        # Accumulate loss
        total_loss += loss.item()

    # Calculate average loss
    average_loss = total_loss / len(dataloader)

    print(f"Epoch [{epoch + 1}/5], Loss: {average_loss:.4f}")
    