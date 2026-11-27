# 🌱 Plant Disease Detection from Leaf Images

A Django-based web application that identifies plant leaf diseases using **Digital Image Processing and Deep Learning**. The system applies image preprocessing, segmentation, and CNN-based classification using MobileNetV2 to predict plant diseases from uploaded leaf images.

## 📌 Project Overview

Plant diseases can affect crop quality and agricultural productivity. This project aims to demonstrate an image-based approach to identifying plant diseases by analyzing leaf images.

Users can upload a leaf image through the web interface. The application processes the image, performs leaf segmentation, and uses a trained CNN model to classify the leaf into one of the supported disease categories.

## ✨ Key Features

- **Image Upload:** Upload leaf images in JPG and PNG formats.
- **Image Preprocessing:** Resize, denoise, and enhance images using OpenCV.
- **Image Segmentation:** Extract leaf regions using HSV color thresholding and morphological operations.
- **Disease Classification:** Predict plant diseases using a trained MobileNetV2 model.
- **Confidence Score:** Display the model's prediction confidence.
- **Disease Information:** Display relevant information about the predicted disease.
- **Prediction History:** View previously processed images and their results.
- **Analytics Dashboard:** Visualize prediction statistics using Chart.js.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Backend Framework | Django |
| Frontend | HTML, CSS, Bootstrap, JavaScript |
| Image Processing | OpenCV, NumPy |
| Deep Learning | TensorFlow, Keras |
| CNN Architecture | MobileNetV2 |
| Database | SQLite |
| Data Visualization | Chart.js |

## 🔬 Image Processing Workflow

The application follows these major processing stages:

### 1. Image Acquisition
The user uploads a plant leaf image through the Django web interface.

### 2. Image Preprocessing
The uploaded image undergoes:
- Image resizing to 224 × 224 pixels.
- Noise reduction using Median Filtering.
- Contrast enhancement using CLAHE (Contrast Limited Adaptive Histogram Equalization).

### 3. Image Segmentation
Leaf regions are extracted using:
- BGR to HSV color space conversion.
- HSV color thresholding.
- Morphological Closing to fill small gaps.
- Morphological Opening to remove small noise.
- Connected Component Analysis to retain the largest region.

### 4. Disease Classification
The processed workflow is followed by CNN-based classification using the trained MobileNetV2 model.

The model predicts the disease category and provides a confidence score.

**Note:** The current classification pipeline uses the original uploaded image as input to the CNN because the model was trained on original PlantVillage images.

### 5. Result Generation
The application displays:
- Predicted plant name.
- Predicted disease.
- Prediction confidence.
- Original uploaded image.
- Preprocessed image.
- Segmented image.
- Disease information.

## 🧠 Deep Learning Model

**MobileNetV2** is used as the CNN architecture for image classification.

The model uses transfer learning with ImageNet-pretrained weights and a custom classification head.

| Model Details | Description |
|---|---|
| Architecture | MobileNetV2 |
| Input Size | 224 × 224 |
| Number of Classes | 14 |
| Learning Approach | Transfer Learning |
| Framework | TensorFlow / Keras |

The model was trained and evaluated using a subset of the PlantVillage dataset.

## 📂 Project Structure

```text
plant_disease_detection/
│
├── config/
│   ├── settings.py
│   └── urls.py
│
├── detector/
│   ├── services/
│   │   ├── preprocessing.py
│   │   ├── segmentation.py
│   │   ├── prediction.py
│   │   └── disease_info.py
│   │
│   ├── templates/
│   ├── models.py
│   ├── forms.py
│   ├── views.py
│   └── urls.py
│
├── dashboard/
│   ├── templates/
│   └── views.py
│
├── ml_model/
│   ├── training/
│   │   ├── dataset.py
│   │   ├── augmentation.py
│   │   ├── split_dataset.py
│   │   ├── train.py
│   │   └── evaluate.py
│   │
│   └── saved_models/
│       ├── mobilenetv2.keras
│       └── class_names.json
│
├── datasets/
│   └── plantvillage/
│       ├── raw/
│       ├── train/
│       ├── validation/
│       └── test/
│
├── templates/
├── static/
├── media/
├── manage.py
└── requirements.txt
```

## ⚙️ Installation and Setup

### Prerequisites

- Python 3.10 or later (use a version compatible with your installed TensorFlow release).
- Git
- pip

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/plant-disease-detection.git
```

### 2. Navigate to the Project Directory

```bash
cd plant-disease-detection
```

### 3. Create a Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate the Environment

**Windows PowerShell:**

```powershell
.venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure the Dataset and Model

Place the PlantVillage dataset in the appropriate dataset directory.

Ensure the trained model files are available at:

```text
ml_model/saved_models/
├── mobilenetv2.keras
└── class_names.json
```

### 7. Apply Database Migrations

```bash
python manage.py makemigrations
python manage.py migrate
```

### 8. Run the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```text
http://127.0.0.1:8000/
```

## 📊 Model Evaluation

The trained MobileNetV2 model achieved approximately **92% test accuracy** on the selected 14-class test dataset.

| Evaluation Metric | Result |
|---|---:|
| Test Accuracy | 92% |
| Macro F1-score | 0.90 |
| Weighted F1-score | 0.92 |

*These results apply to the project's test dataset and do not guarantee the same performance on real-world images.*

## 🎯 Learning Outcomes

Through this project, I gained practical experience in:

- Understanding digital image processing techniques.
- Applying image enhancement and segmentation methods.
- Working with CNN architectures and transfer learning.
- Training and evaluating deep learning models.
- Integrating a trained model into a Django application.
- Developing an end-to-end image classification workflow.

## 🚀 Future Improvements

- Improve segmentation for complex natural backgrounds.
- Expand the number of supported plant diseases.
- Improve model performance on real-world leaf images.
- Explore more advanced segmentation techniques.
- Add additional model evaluation and comparison methods.

## 📚 Dataset

**PlantVillage Dataset**

The project uses the PlantVillage dataset for model training, validation, and testing.

Dataset source: https://www.kaggle.com/datasets/emmarex/plantdisease

## 👨‍💻 Author

**Rijo Varghese**

- GitHub: https://github.com/codebyrv
- LinkedIn: https://www.linkedin.com/in/rijo-varghese225/

---

⭐ If you find this project interesting, feel free to explore the repository!

*Developed as a mini project for the Digital Image Processing subject.*
