import torch

x = torch.tensor([
    [10, 20, 30],
    [40, 50, 60],
    [70, 80, 90]
])

# accessing 50
print(x[1, 1])

print(x[1, :])

print(x[:, 2])

# slicing
print(x[0:2, 1:3])


a = torch.tensor([
    [1, 2, 3],
    [4, 5, 6]
])

b = torch.tensor([10, 20, 30])

print(a + b)