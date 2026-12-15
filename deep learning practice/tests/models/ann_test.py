import torch
from src.models.ann import SimpleANN

model = SimpleANN()
x = torch.randn(16, 4)
output = model(x)
print(output.shape)