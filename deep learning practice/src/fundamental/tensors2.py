import torch

scaler = torch.tensor(25)
scaler_1D = torch.tensor([10, 20, 30, 40])
scaler_2D = torch.arange(1, 7).reshape(3, 2)

print(scaler_2D.shape)
print(scaler_2D.ndim)
print(scaler_2D.size())

a = torch.tensor([10, 20, 30])
b = torch.tensor([2, 4, 5])

print(a + b)
print(a - b)
print(a * b)
print(a / b)

a = torch.tensor([
    [1, 2],
    [3, 4]
])

b = torch.tensor([
    [5, 6],
    [7, 8]
])

print(torch.matmul(a, b))