import torch

x = torch.tensor(4.0, requires_grad=True)

y = 3 * x ** 2 + 2 * x + 5
y.backward()
print(x)
print(y)
print(x.grad)
print(x.grad_fn)

x.grad.zero_() # this reset the value of x.grad to 0
z = x ** 3 + 2 * x ** 2
z.backward()
print(x.grad)

