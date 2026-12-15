import torch
from torch import nn

class SimpleANN(nn.Module):
    def __init__(self):
        super().__init__()

        self.fc1 = nn.Linear(4, 3)
        self.relu = nn.ReLU()

    def forward(self, x):
        x = self.fc1(x)
        x = self.relu(x)
        return x

model = SimpleANN()
x = torch.randn(1, 4)
output = model(x)
print(output.shape)

for name, parameter in model.named_parameters():
    print(name)
    print(parameter.shape)