import torch

x = torch.tensor(5.0, requires_grad=True)
print(x)
print(x.requires_grad)

y = x**2 + 3*x + 2
print(y)