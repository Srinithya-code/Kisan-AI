"""
train_disease_model.py
----------------------
Trains a PyTorch ResNet18 model on the HuggingFace 'beans' dataset
for crop disease classification.

The beans dataset has 3 classes:
  0: angular_leaf_spot
  1: bean_rust
  2: healthy

Output:
  models/disease_model.pth     - Trained model weights
  models/disease_classes.json  - Class index to name mapping

Run ONLY ONCE to train and save the model:
  python services/train_disease_model.py
"""

import os
import json
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader
from torchvision import models, transforms

# ─── Configuration ────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_SAVE_PATH = os.path.join(MODELS_DIR, "disease_model.pth")
CLASSES_SAVE_PATH = os.path.join(MODELS_DIR, "disease_classes.json")

BATCH_SIZE = 32
EPOCHS = 5
LEARNING_RATE = 0.001

# Determine device (GPU if available, else CPU)
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# ─── Data Transformations ─────────────────────────────────────────────────────
# Standard ResNet ImageNet normalisation
train_transforms = transforms.Compose([
    transforms.RandomResizedCrop(224),
    transforms.RandomHorizontalFlip(),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

val_transforms = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])


def get_dataloaders():
    """Load the HuggingFace Beans dataset and create PyTorch DataLoaders."""
    try:
        from datasets import load_dataset
    except ImportError:
        raise ImportError("Please install datasets: pip install datasets")

    print("[INFO] Loading 'beans' dataset from HuggingFace...")
    dataset = load_dataset("beans")

    # Extract class names
    class_names = dataset["train"].features["labels"].names
    os.makedirs(MODELS_DIR, exist_ok=True)
    with open(CLASSES_SAVE_PATH, "w") as f:
        json.dump(class_names, f)
    print(f"[INFO] Saved class names: {class_names}")

    # Custom Dataset Wrapper for HuggingFace -> PyTorch
    class BeansDataset(torch.utils.data.Dataset):
        def __init__(self, hf_dataset, transform):
            self.dataset = hf_dataset
            self.transform = transform

        def __len__(self):
            return len(self.dataset)

        def __getitem__(self, idx):
            item = self.dataset[idx]
            # Convert PIL image to tensor
            image = self.transform(item["image"].convert("RGB"))
            label = torch.tensor(item["labels"], dtype=torch.long)
            return image, label

    train_ds = BeansDataset(dataset["train"], train_transforms)
    val_ds = BeansDataset(dataset["validation"], val_transforms)

    train_loader = DataLoader(train_ds, batch_size=BATCH_SIZE, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_ds, batch_size=BATCH_SIZE, shuffle=False, num_workers=0)

    return train_loader, val_loader, len(class_names)


def build_model(num_classes: int):
    """Load a pretrained ResNet18 and replace the final fully connected layer."""
    print("[INFO] Building ResNet18 model...")
    # Use weights parameter instead of deprecated pretrained=True
    model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
    
    # Freeze earlier layers (optional, but speeds up training)
    for param in model.parameters():
        param.requires_grad = False
        
    # Replace the classification head
    num_ftrs = model.fc.in_features
    model.fc = nn.Linear(num_ftrs, num_classes)
    
    return model.to(DEVICE)


def train_model():
    """Main training loop."""
    print(f"[INFO] Using device: {DEVICE}")
    train_loader, val_loader, num_classes = get_dataloaders()
    model = build_model(num_classes)

    criterion = nn.CrossEntropyLoss()
    # Only optimise the fully connected layer parameters
    optimizer = optim.Adam(model.fc.parameters(), lr=LEARNING_RATE)

    print(f"[INFO] Starting training for {EPOCHS} epochs...")
    best_acc = 0.0

    for epoch in range(EPOCHS):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0

        for inputs, labels in train_loader:
            inputs, labels = inputs.to(DEVICE), labels.to(DEVICE)

            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * inputs.size(0)
            _, preds = torch.max(outputs, 1)
            correct += torch.sum(preds == labels.data).item()
            total += labels.size(0)

        epoch_loss = running_loss / total
        epoch_acc = correct / total

        # Validation phase
        model.eval()
        val_correct = 0
        val_total = 0
        with torch.no_grad():
            for inputs, labels in val_loader:
                inputs, labels = inputs.to(DEVICE), labels.to(DEVICE)
                outputs = model(inputs)
                _, preds = torch.max(outputs, 1)
                val_correct += torch.sum(preds == labels.data).item()
                val_total += labels.size(0)
                
        val_acc = val_correct / val_total
        print(f"Epoch {epoch+1}/{EPOCHS} - Train Loss: {epoch_loss:.4f} Acc: {epoch_acc:.4f} | Val Acc: {val_acc:.4f}")

        # Save best model
        if val_acc > best_acc:
            best_acc = val_acc
            torch.save(model.state_dict(), MODEL_SAVE_PATH)
            print(f"  -> Saved new best model (Acc: {best_acc:.4f})")

    print("[DONE] Training complete.")


if __name__ == "__main__":
    train_model()
