from src.datasets.dataset import create_loader

dataloader = create_loader()

for inputs, labels in dataloader:
    print("Input Shape : ", inputs.shape)
    print("Labels Shape : ", labels.shape)
    print("Labels : ", labels)
    break