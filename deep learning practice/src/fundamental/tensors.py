import torch

scaler = torch.tensor(10)
print(scaler)

vector = torch.tensor([10, 20, 30])
print(vector)

matrix = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])
print(matrix)

print(torch.zeros(2,3))
print(torch.ones(2,3))
print(torch.rand(2, 4))
print(torch.arange(0, 10))
print(torch.linspace(0, 10, steps=10))

print()
print()

print(matrix.shape)
print(matrix.ndim)
print(matrix.size())
print(matrix.numel())

a = torch.tensor([1, 2, 3])
b = torch.tensor([1, 2, 3])
print()
print()
print(a + b)
print(a - b)
print(a * b)
print(a / b)

print()
print()

result = torch.matmul(a, b) # matrix multiplication
print(result)

x = torch.arange(1, 5)
print(x)
reshape_x = x.reshape(2, 2)
print(reshape_x)

x = torch.tensor([[1, 2, 3]])

print(x.squeeze())
print(x.unsqueeze(0))