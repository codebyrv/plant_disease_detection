from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
import tensorflow as tf
from sklearn.metrics import confusion_matrix, ConfusionMatrixDisplay, classification_report

from dataset import load_datasets

BASE_DIR = Path(__file__).resolve().parents[2]
MODEL_PATH = BASE_DIR / "ml_model" / "saved_models" / "mobilenetv2.keras"
DATA_ROOT = BASE_DIR / "datasets" / "plantvillage"
RESULTS = BASE_DIR / "ml_model" / "results"

def main():
    RESULTS.mkdir(parents=True, exist_ok=True)
    _, _, test_ds, class_names = load_datasets(DATA_ROOT)
    model = tf.keras.models.load_model(MODEL_PATH)
    y_true = np.concatenate([labels.numpy().argmax(axis=1) for _, labels in test_ds])
    probabilities = model.predict(test_ds)
    y_pred = probabilities.argmax(axis=1)
    print(classification_report(y_true, y_pred, target_names=class_names))
    matrix = confusion_matrix(y_true, y_pred)
    display = ConfusionMatrixDisplay(matrix, display_labels=class_names)
    display.plot(xticks_rotation=90, include_values=False)
    plt.tight_layout()
    plt.savefig(RESULTS / "confusion_matrix.png", dpi=160)
    plt.close()

if __name__ == "__main__":
    main()
