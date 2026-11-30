"""Optional image classifier loader for a locally trained disaster damage model."""
from pathlib import Path

CLASS_NAMES = ["no_visible_damage", "flood_damage", "cyclone_damage", "infrastructure_damage"]

def predict_image(image, weights_path="models/disaster_resnet18.pt"):
    try:
        import torch
        from torchvision import models, transforms
    except ImportError as exc:
        raise RuntimeError("Install torch and torchvision to use image classification.") from exc
 path = Path(weights_path)
    if not path.exists():
        raise FileNotFoundError(f"Trained weights not found at {path}. Follow README training instructions first.")
 model = models.resnet18(weights=None)
 model.fc = torch.nn.Linear(model.fc.in_features, len(CLASS_NAMES))
 model.load_state_dict(torch.load(path, map_location="cpu"))
 model.eval()
 transform = transforms.Compose([transforms.Resize((224, 224)), transforms.ToTensor(),
 transforms.Normalize([0.485,0.456,0.406],[0.229,0.224,0.225])])
    with torch.no_grad():
 probs = torch.softmax(model(transform(image.convert("RGB")).unsqueeze(0)), dim=1)[0]
 idx = int(probs.argmax())
    return {"label": CLASS_NAMES[idx], "confidence": float(probs[idx])}
