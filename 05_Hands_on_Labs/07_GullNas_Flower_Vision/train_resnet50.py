#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
GullNas Vision — Unified ResNet-50 Fine-Tuning Pipeline (PyTorch)
Trains the exact torchvision ResNet-50 architecture & ImageNet preprocessing used by app.py.
Automatically downloads the official Huawei 5-class flower dataset if missing locally.
"""
import os
import time
import zipfile
import urllib.request
import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms
import torchvision.models as models
from torch.utils.data import DataLoader

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TRAIN_ZIP_URL = "https://ascend-professional-construction-dataset.obs.myhuaweicloud.com/deep-learning/flower_photos_train.zip"
TEST_ZIP_URL = "https://ascend-professional-construction-dataset.obs.myhuaweicloud.com/deep-learning/flower_photos_test.zip"

TRAIN_DIR = os.path.join(BASE_DIR, "flower_photos_train", "flower_photos_train")
TEST_DIR = os.path.join(BASE_DIR, "flower_photos_test", "flower_photos_test")
MODEL_OUT = os.path.join(BASE_DIR, "resnet50.pth")


def ensure_dataset():
    for folder_name, target_dir, url in [
        ("flower_photos_train", TRAIN_DIR, TRAIN_ZIP_URL),
        ("flower_photos_test", TEST_DIR, TEST_ZIP_URL),
    ]:
        if os.path.isdir(target_dir):
            continue
        zip_path = os.path.join(BASE_DIR, f"{folder_name}.zip")
        print(f"[*] Downloading {folder_name}.zip from Huawei Cloud OBS...")
        urllib.request.urlretrieve(url, zip_path)
        extract_root = os.path.join(BASE_DIR, folder_name)
        os.makedirs(extract_root, exist_ok=True)
        with zipfile.ZipFile(zip_path, "r") as zf:
            zf.extractall(extract_root)
        os.remove(zip_path)
        print(f"[+] Extracted {folder_name} successfully.")


def build_model(num_classes=5, pretrained=True):
    weights = models.ResNet50_Weights.DEFAULT if pretrained else None
    model = models.resnet50(weights=weights)
    model.fc = nn.Sequential(
        nn.Dropout(0.3),
        nn.Linear(model.fc.in_features, num_classes),
    )
    return model


def main():
    ensure_dataset()

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    use_amp = (device.type == "cuda")
    gpu_label = torch.cuda.get_device_name(0) if use_amp else "CPU"
    print(f"=== GullNas Vision • ResNet-50 Training on {gpu_label} ({device}) ===")

    transform_train = transforms.Compose([
        transforms.RandomResizedCrop((224, 224), scale=(0.8, 1.0)),
        transforms.RandomHorizontalFlip(),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    transform_test = transforms.Compose([
        transforms.Resize(256),
        transforms.CenterCrop((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    train_dataset = torchvision.datasets.ImageFolder(TRAIN_DIR, transform=transform_train)
    test_dataset = torchvision.datasets.ImageFolder(TEST_DIR, transform=transform_test)

    train_loader = DataLoader(train_dataset, batch_size=16, shuffle=True, num_workers=0, pin_memory=use_amp)
    test_loader = DataLoader(test_dataset, batch_size=16, shuffle=False, num_workers=0, pin_memory=use_amp)

    print(f"Classes: {train_dataset.classes} | Train: {len(train_dataset)} | Test: {len(test_dataset)}")

    model = build_model(num_classes=5, pretrained=True).to(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = optim.AdamW(model.parameters(), lr=1e-4, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=8)
    scaler = torch.amp.GradScaler("cuda", enabled=use_amp)

    epochs = 8
    best_acc = 0.0
    t0 = time.time()

    for epoch in range(epochs):
        model.train()
        running_loss = 0.0
        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            optimizer.zero_grad()
            with torch.amp.autocast("cuda", enabled=use_amp):
                outputs = model(inputs)
                loss = criterion(outputs, labels)
            scaler.scale(loss).backward()
            scaler.step(optimizer)
            scaler.update()
            running_loss += loss.item()

        scheduler.step()
        avg_loss = running_loss / max(len(train_loader), 1)

        model.eval()
        correct, total = 0, 0
        with torch.no_grad():
            for inputs, labels in test_loader:
                inputs, labels = inputs.to(device), labels.to(device)
                with torch.amp.autocast("cuda", enabled=use_amp):
                    outputs = model(inputs)
                preds = outputs.argmax(dim=1)
                total += labels.size(0)
                correct += (preds == labels).sum().item()

        acc = 100.0 * correct / max(total, 1)
        print(f"Epoch [{epoch + 1}/{epochs}] — Avg Loss: {avg_loss:.4f} | Test Accuracy: {acc:.2f}%")
        if acc >= best_acc:
            best_acc = acc
            torch.save(model.state_dict(), MODEL_OUT)

    print(f"\n[+] Training finished in {time.time() - t0:.1f}s | Best Accuracy: {best_acc:.2f}% | Saved -> {MODEL_OUT}")


if __name__ == "__main__":
    main()
