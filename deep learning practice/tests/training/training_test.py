import torch
from torch import nn
from src.models.ann import SimpleANN
from src.datasets.dataset import create_loader

model = SimpleANN()

criterion = nn.CrossEntropyLoss()

optimizer = torch.optim.Adam(
    model.parameters(),
    lr=0.001
)

x = torch.randn(16, 4)
labels = torch.randint(0, 3, (16,))

predictions = model(x)

loss = criterion(predictions, labels)

print("Prediction Shape : ", predictions.shape)
print("Labels Shape : ", labels.shape)
print("Loss : ", loss.item())

# Store the original weights
original_weights = model.fc1.weight.clone().detach()

# Calculate gradients
optimizer.zero_grad()
loss.backward()

# Update model weights
optimizer.step()

# Check whether weights changed
updated_weights = model.fc1.weight.detach()

print("Weights changed:", not torch.equal(original_weights, updated_weights))
