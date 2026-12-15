import torch
class ModelEvaluator:
    def calculate_accuracy(self, outputs, labels):
        predictions = torch.argmax(outputs, dim=1)
        
        correct = (predictions == labels).sum().item()

        accuracy = correct / len(labels)

        return accuracy