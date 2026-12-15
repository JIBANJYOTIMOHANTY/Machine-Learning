import torch
from src.evaluation.evaluator import ModelEvaluator

outputs = torch.tensor([
    [0.2, 0.8, 0.1],
    [0.9, 0.3, 0.2],
    [0.1, 0.2, 0.7],
    [0.6, 0.2, 0.1]
])

labels = torch.tensor([1, 0, 2, 1])

evaluator = ModelEvaluator()

accuracy = evaluator.calculate_accuracy(outputs, labels)

print(f"Accuracy: {accuracy * 100:.2f}%")