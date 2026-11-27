# Plant Disease Detection (DIP + CNN)

## Setup (Windows PowerShell)

```powershell
py -3.11 -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python manage.py makemigrations detector
python manage.py migrate
python manage.py runserver
```

Open http://127.0.0.1:8000/

## Dataset layout

Place the extracted PlantVillage class directories under `datasets/plantvillage/raw/`.
Create train, validation and test folders with the same class subfolders before training.
A 70/15/15 stratified split is a reasonable starting point. Avoid putting duplicate or near-duplicate images across splits.

## Train

After preparing the split folders:

```powershell
cd ml_model/training
python train.py
python evaluate.py
```

The scripts expect TensorFlow to be installed and the `train`, `validation`, and `test` directories to contain class subfolders.

## Important limitations

- The HSV green-range segmentation is a simple baseline. It may fail on yellow/brown leaves, varied lighting, or complex backgrounds. Compare it against original-image classification and document the results.
- PlantVillage images often have controlled backgrounds. Good test accuracy on this dataset does not guarantee performance on real field photos.
- The disease information module contains generic fallback advice, not a complete verified agronomy database. Confirm diagnoses before treatment.
- For a laptop with limited RAM, train in smaller batches or use a hosted notebook/Colab. TensorFlow package support depends on your Python version and operating system.
- No user-facing login or registration pages are implemented. Django's standard auth app remains installed because it is part of the default project setup.
