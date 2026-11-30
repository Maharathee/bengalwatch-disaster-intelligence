# BengalWatch AI — Multimodal Disaster Intelligence

A research prototype for organizing community flood and cyclone reports. It combines transparent Bengali/English keyword triage, an optional locally trained image classifier, and a session-based incident table/map.

## Features
- Bengali and English report keyword triage with LOW/MEDIUM/HIGH priority hints.
- Optional ResNet18 image classifier for four damage categories (requires training data and weights).
- Incident log with manually supplied location coordinates, map view, and CSV export.
- Explicit uncertainty and human-review warnings.

## Run
```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\\Scripts\\activate
pip install -r requirements.txt
streamlit run app.py
```

## Train the image classifier
Place labelled images in an ImageFolder structure:
```
data/images/train/no_visible_damage/
data/images/train/flood_damage/
data/images/train/cyclone_damage/
data/images/train/infrastructure_damage/
data/images/val/
```
Then run `python train_image_model.py`. The script uses ImageNet-pretrained ResNet18 and saves weights to `models/disaster_resnet18.pt`. Do not use predictions operationally without representative, carefully labelled, locally validated data. The model weights and datasets are not included in this repository.

## Limitations and responsible use
The text classifier is keyword-based, not a trained Bengali NLP model. Priority is a heuristic, not a verified severity score. Image classification does nothing until a model is trained on appropriate labelled data. The map only plots coordinates entered by the user; it does not geocode place names. Reports and map entries remain in the current Streamlit session and are not a live government feed. This project must not be used as an emergency dispatch or official warning system.
