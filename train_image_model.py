"""Train ResNet18 on a labelled folder dataset using ImageFolder.
Expected folders: data/images/train/&lt;class&gt;/*.jpg and data/images/val/&lt;class&gt;/*.jpg
Class folder names must match CLASS_NAMES in bengalwatch/image_model.py.
"""
from pathlib import Path
import torch
from torch import 
from torch.utils.data import DataLoader
from torchvision import datasets, models, transforms

DATA = Path("data/images")
BATCH_SIZE, EPOCHS, LR = 16, 5, 1e-4

def main():
 train_tf = transforms.Compose([transforms.Resize((224,224)), transforms.RandomHorizontalFlip(), transforms.ToTensor(), transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
 val_tf = transforms.Compose([transforms.Resize((224,224)), transforms.ToTensor(), transforms.Normalize([.485,.456,.406],[.229,.224,.225])])
 train = datasets.ImageFolder(DATA / "train", transform=train_tf)
 val = datasets.ImageFolder(DATA / "val", transform=val_tf)
    if train.classes != val.classes:
        raise ValueError("Train and validation class folders must match.")
    print("Classes:", train.classes)
 train_loader = DataLoader(train, batch_size=BATCH_SIZE, shuffle=True)
 val_loader = DataLoader(val, batch_size=BATCH_SIZE)
 model = models.resnet18(weights=models.ResNet18_Weights.DEFAULT)
 model.fc = nn.Linear(model.fc.in_features, len(train.classes))
 optimizer = torch.optim.AdamW(model.parameters(), lr=LR)
 loss_fn = nn.CrossEntropyLoss()
    for epoch in range(EPOCHS):
 model.train(); total = correct = loss_sum = 0
        for images, labels in train_loader:
 optimizer.zero_grad(); logits = model(images); loss = loss_fn(logits, labels)
 loss.backward(); optimizer.step(); loss_sum += loss.item()*len(labels)
 correct += (logits.argmax(1)==labels).sum().item(); total += len(labels)
 model.eval(); vtotal = vcorrect = 0
        with torch.no_grad():
            for images, labels in val_loader:
 logits = model(images); vcorrect += (logits.argmax(1)==labels).sum().item(); vtotal += len(labels)
        print(f"Epoch {epoch+1}: train_loss={loss_sum/max(total,1):.4f} train_acc={correct/max(total,1):.3f} val_acc={vcorrect/max(vtotal,1):.3f}")
    Path("models").mkdir(exist_ok=True); torch.save(model.state_dict(), "models/disaster_resnet18.pt")
    print("Saved models/disaster_resnet18.pt")

if __name__ == "__main__": main()
