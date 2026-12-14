import torch

x = torch.tensor(5.0, requires_grad=True)
y = x**2 + 3*x + 2

print(y)
print(y.grad_fn)

y.backward()
print(x.grad)

x = torch.tensor(5.0, requires_grad=True)
y = x ** 2
y.backward()
print(x.grad)

z = x ** 3
z.backward()
print(x.grad) #accumulates the value previous y + z