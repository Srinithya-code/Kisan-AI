"""
disease_inference.py
--------------------
Loads the trained ResNet18 model and performs inference on uploaded images.
Provides treatment solutions based on the predicted bean crop disease.
"""

import os
import json
import torch
from torchvision import models, transforms
from PIL import Image

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODELS_DIR = os.path.join(BASE_DIR, "models")
MODEL_PATH = os.path.join(MODELS_DIR, "disease_model.pth")
CLASSES_PATH = os.path.join(MODELS_DIR, "disease_classes.json")

# Treatment dictionary mapping class names to agricultural solutions
TREATMENTS = {
    "angular_leaf_spot": (
        "**Angular Leaf Spot**\n\n"
        "**Solution:**\n"
        "- Apply copper-based fungicides (e.g., Copper Hydroxide).\n"
        "- Practice crop rotation (avoid beans in the same field for 2-3 years).\n"
        "- Ensure seeds are certified disease-free.\n"
        "- Avoid working in fields when leaves are wet to prevent spreading."
    ),
    "bean_rust": (
        "**Bean Rust**\n\n"
        "**Solution:**\n"
        "- Apply fungicides containing chlorothalonil or tebuconazole at first sign of disease.\n"
        "- Remove and destroy severely infected plant debris.\n"
        "- Ensure adequate plant spacing for good air circulation.\n"
        "- Plant rust-resistant bean varieties in future seasons."
    ),
    "healthy": (
        "**Healthy Crop**\n\n"
        "**Observation:**\n"
        "- No visible signs of disease detected.\n"
        "- Continue standard watering, fertilisation, and regular scouting."
    )
}

# Image transformations (must match the validation transforms used in training)
inference_transforms = transforms.Compose([
    transforms.Resize(256),
    transforms.CenterCrop(224),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

_model = None
_class_names = None
DEVICE = torch.device("cpu") # Use CPU for inference in the Streamlit app

def _load_model():
    global _model, _class_names
    
    if _model is not None and _class_names is not None:
        return _model, _class_names

    if not os.path.exists(MODEL_PATH) or not os.path.exists(CLASSES_PATH):
        raise FileNotFoundError(
            "Disease model weights or classes not found.\n"
            "Please run `python services/train_disease_model.py` first."
        )

    # Load class names
    with open(CLASSES_PATH, "r") as f:
        _class_names = json.load(f)

    # Reconstruct the model architecture
    _model = models.resnet18(weights=None)
    num_ftrs = _model.fc.in_features
    _model.fc = torch.nn.Linear(num_ftrs, len(_class_names))
    
    # Load trained weights
    _model.load_state_dict(torch.load(MODEL_PATH, map_location=DEVICE, weights_only=True))
    _model.eval()
    _model.to(DEVICE)
    
    return _model, _class_names


def predict_disease(image: Image.Image) -> tuple[str, str, float]:
    """
    Predicts the disease from an image and returns the label,
    the recommended solution, and the confidence score.
    """
    model, class_names = _load_model()
    
    # Ensure image is in RGB format
    image = image.convert('RGB')
    
    # Transform and add batch dimension
    input_tensor = inference_transforms(image).unsqueeze(0).to(DEVICE)
    
    with torch.no_grad():
        outputs = model(input_tensor)
        probabilities = torch.nn.functional.softmax(outputs[0], dim=0)
        confidence, predicted_idx = torch.max(probabilities, 0)
        
    predicted_class = class_names[predicted_idx.item()]
    confidence_score = confidence.item()
    
    # Get treatment
    solution = TREATMENTS.get(predicted_class, "No treatment information available.")
    
    # Format class name nicely for display
    display_name = predicted_class.replace("_", " ").title()
    
    return display_name, solution, confidence_score
