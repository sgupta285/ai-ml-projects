import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torchvision import datasets, transforms

def get_data_loader(training = True):
 """
 TODO: implement this function.

 INPUT: 
 An optional boolean argument (default value is True for training dataset)

 RETURNS:
 Dataloader for the training set (if training = True) or the test set (if training = False)
 """
 """
 Get DataLoader for the FashionMNIST dataset.
 """
 transform = transforms.Compose([
 transforms.ToTensor(),
 transforms.Normalize((0.1307,), (0.3081,))
 ])
 
 dataset = datasets.FashionMNIST('./data', train=training, download=True, transform=transform)
 loader = torch.utils.data.DataLoader(dataset, batch_size=64, shuffle=training)
 return loader

def build_model():
 """
 TODO: implement this function.

 INPUT: 
 None

 RETURNS:
 An untrained neural network model
 """
 model = nn.Sequential(
 nn.Flatten(),
 nn.Linear(28*28, 128),
 nn.ReLU(),
 nn.Linear(128, 64),
 nn.ReLU(),
 nn.Linear(64, 10)
 )
 return model

def train_model(model, train_loader, criterion, T):
 """
 TODO: implement this function.

 INPUT: 
 model - the model produced by the previous function
 train_loader - the train DataLoader produced by the first function
 criterion - cross-entropy 
 T - number of epochs for training

 RETURNS:
 None
 """
 optimizer = optim.SGD(model.parameters(), lr=0.001, momentum=0.9)
 model.train()
 
 for epoch in range(T):
 total_loss = 0
 correct = 0
 total = 0
 
 for data, target in train_loader:
 optimizer.zero_grad()
 output = model(data)
 loss = criterion(output, target)
 loss.backward()
 optimizer.step()
 
 total_loss += loss.item() * data.size(0)
 _, predicted = torch.max(output.data, 1)
 total += target.size(0)
 correct += (predicted == target).sum().item()
 
 average_loss = total_loss / total
 accuracy = 100 * correct / total
 
 print(f'Train Epoch: {epoch} Accuracy: {correct}/{total}({accuracy:.2f}%) Loss: {average_loss:.3f}')

 

def evaluate_model(model, test_loader, criterion, show_loss = True):
 """
 TODO: implement this function.

 INPUT: 
 model - the the trained model produced by the previous function
 test_loader - the test DataLoader
 criterion - cropy-entropy 

 RETURNS:
 None
 """
 model.eval()
 test_loss = 0
 correct = 0
 with torch.no_grad():
 for data, target in test_loader:
 output = model(data)
 test_loss += criterion(output, target).item() * data.size(0) # Multiply by batch size
 pred = output.argmax(dim=1, keepdim=True) # get the index of the max log-probability
 correct += pred.eq(target.view_as(pred)).sum().item()

 test_loss /= len(test_loader.dataset)
 accuracy = 100. * correct / len(test_loader.dataset)
 
 if show_loss:
 print(f'Average loss: {test_loss:.4f}')
 print(f'Test set: Accuracy: {accuracy:.2f}%')

 

def predict_label(model, test_images, index):
 
 """
 TODO: implement this function.

 INPUT: 
 model - the trained model
 test_images - a tensor. test image set of shape Nx1x28x28
 index - specific index i of the image to be tested: 0 <= i <= N - 1

 RETURNS:
 None
 """
 model.eval()
 with torch.no_grad():
 logits = model(test_images[index].unsqueeze(0))
 probabilities = F.softmax(logits, dim=1)
 top_probabilities, top_indices = torch.topk(probabilities, 3)

 class_names = ['T-shirt/top', 'Trouser', 'Pullover', 'Dress', 'Coat', 'Sandal', 'Shirt', 'Sneaker', 'Bag', 'Ankle Boot']
 
 for i in range(3):
 class_index = top_indices[0][i]
 probability = top_probabilities[0][i].item() * 100
 class_name = class_names[class_index]
 print(f"{class_name}: {probability:.2f}%")

if __name__ == '__main__':
 '''
 Feel free to write your own test code here to exaime the correctness of your functions. 
 Note that this part will not be graded.
 '''
 criterion = nn.CrossEntropyLoss()
 train_loader = get_data_loader(True)
 test_loader = get_data_loader(False)
 model = build_model()

 print("Starting training...")
 train_model(model, train_loader, criterion, 1)

 print("\nEvaluating model...")
 evaluate_model(model, test_loader, criterion)

 test_images, _ = next(iter(test_loader)) 
 print("\nPredicting labels for the first test image...")
 predict_label(model, test_images, 0)
