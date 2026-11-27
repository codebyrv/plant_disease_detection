from pathlib import Path
import json
import tensorflow as tf

from dataset import load_datasets
from augmentation import build_augmentation

BASE_DIR = Path(__file__).resolve().parents[2]
DATA_ROOT = BASE_DIR / "datasets" / "plantvillage"
MODEL_DIR = BASE_DIR / "ml_model" / "saved_models"
RESULTS_DIR = BASE_DIR / "ml_model" / "results"

def main():
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    RESULTS_DIR.mkdir(parents=True, exist_ok=True)
    train_ds, val_ds, test_ds, class_names = load_datasets(DATA_ROOT)

    # MobileNetV2 expects pixels scaled to [-1, 1].
    preprocess = tf.keras.layers.Rescaling(1.0 / 127.5, offset=-1)
    base = tf.keras.applications.MobileNetV2(
        input_shape=(224, 224, 3), include_top=False,
        weights="imagenet"
    )
    base.trainable = False

    inputs = tf.keras.Input(shape=(224, 224, 3))
    x = build_augmentation()(inputs)
    x = preprocess(x)
    x = base(x, training=False)
    x = tf.keras.layers.GlobalAveragePooling2D()(x)
    x = tf.keras.layers.Dropout(0.25)(x)
    outputs = tf.keras.layers.Dense(len(class_names), activation="softmax")(x)
    model = tf.keras.Model(inputs, outputs)

    model.compile(
        optimizer=tf.keras.optimizers.Adam(learning_rate=1e-3),
        loss="categorical_crossentropy",
        metrics=["accuracy"],
    )
    callbacks = [
        tf.keras.callbacks.EarlyStopping(patience=4, restore_best_weights=True, monitor="val_loss"),
        tf.keras.callbacks.ModelCheckpoint(MODEL_DIR / "mobilenetv2.keras", save_best_only=True, monitor="val_loss"),
        tf.keras.callbacks.ReduceLROnPlateau(patience=2, factor=0.2),
    ]
    history = model.fit(train_ds, validation_data=val_ds, epochs=15, callbacks=callbacks)
    model = tf.keras.models.load_model(MODEL_DIR / "mobilenetv2.keras")
    loss, accuracy = model.evaluate(test_ds, verbose=1)
    print(f"Test accuracy: {accuracy:.4f}; test loss: {loss:.4f}")

    with open(MODEL_DIR / "class_names.json", "w", encoding="utf-8") as f:
        json.dump(class_names, f, indent=2)

    # Fine-tuning is intentionally left as a later experiment after this baseline works.
    return history

if __name__ == "__main__":
    main()
