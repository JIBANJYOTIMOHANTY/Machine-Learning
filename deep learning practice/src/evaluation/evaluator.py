import torch
class ModelEvaluator:
    def calculate_accuracy(self, outputs, labels):
        predictions = torch.argmax(outputs, dim=1)
        
        correct = (predictions == labels).sum().item()

        accuracy = correct / len(labels)

        return accuracy
    
    def evaluate(self, model, data_loader):
        model.eval()
        total_correct = 0
        total_samples = 0
        
        with torch.no_grad():
            for inputs, labels in data_loader:
                # Forward propagation
                outputs = model(inputs)
                
                # Get predicted classes
                predictions = torch.argmax(outputs, dim=1)
                
                # Count correct predictions
                total_correct += (predictions == labels).sum().item()
                
                # Count total samples
                total_samples += labels.size(0)
                
        # Calculate overall accuracy
        accuracy = total_correct / total_samples
        return accuracy
