# # import json
# # from pathlib import Path
# # import numpy as np
# # from django.conf import settings

# # MODEL_PATH = settings.BASE_DIR / "ml_model" / "saved_models" / "mobilenetv2.keras"
# # CLASSES_PATH = settings.BASE_DIR / "ml_model" / "saved_models" / "class_names.json"
# # _model = None
# # _class_names = None

# # def load_model():
# #     global _model, _class_names
# #     if _model is None:
# #         if not MODEL_PATH.exists() or not CLASSES_PATH.exists():
# #             raise FileNotFoundError(
# #                 "CNN model is not trained yet. Train the model and create "
# #                 "mobilenetv2.keras and class_names.json first."
# #             )
# #         import tensorflow as tf
# #         _model = tf.keras.models.load_model(MODEL_PATH)
# #         with open(CLASSES_PATH, "r", encoding="utf-8") as file:
# #             _class_names = json.load(file)
# #     return _model, _class_names

# # def predict_image(image_path):
# #     import tensorflow as tf
# #     model, class_names = load_model()
# #     image = tf.keras.utils.load_img(image_path, target_size=(224, 224))
# #     array = tf.keras.utils.img_to_array(image)
# #     array = tf.expand_dims(array, 0)
# #     # MobileNetV2 preprocessing is included in the training model.
# #     probabilities = model.predict(array, verbose=0)[0]
# #     index = int(np.argmax(probabilities))
# #     label = class_names[index]
# #     confidence = float(probabilities[index]) * 100
# #     return label, confidence




# import json
# from pathlib import Path

# import numpy as np
# from django.conf import settings


# # Model file paths
# MODEL_PATH = settings.BASE_DIR / "ml_model" / "saved_models" / "mobilenetv2.keras"
# CLASSES_PATH = settings.BASE_DIR / "ml_model" / "saved_models" / "class_names.json"

# # Cached model and class names
# _model = None
# _class_names = None


# def load_model():
#     global _model, _class_names

#     # Load model only once
#     if _model is None:

#         if not MODEL_PATH.exists() or not CLASSES_PATH.exists():
#             raise FileNotFoundError(
#                 "CNN model is not trained yet. Train the model and create "
#                 "mobilenetv2.keras and class_names.json first."
#             )

#         import tensorflow as tf

#         _model = tf.keras.models.load_model(MODEL_PATH)

#         with open(CLASSES_PATH, "r", encoding="utf-8") as file:
#             _class_names = json.load(file)

#         # Verify model output and class count
#         if _model.output_shape[-1] != len(_class_names):
#             _model = None
#             _class_names = None
#             raise ValueError("Model output count does not match class names.")

#     return _model, _class_names


# def predict_image(image_path):

#     import tensorflow as tf

#     model, class_names = load_model()

#     # Load image and resize
#     img = tf.keras.utils.load_img(
#         image_path,
#         target_size=(224, 224)
#     )

#     # Convert image into NumPy array
#     array = tf.keras.utils.img_to_array(img)

#     # Add batch dimension
#     array = np.expand_dims(array, axis=0)

#     # Preprocessing is already included in the trained model
#     probabilities = model.predict(array, verbose=0)[0]

#     # Find highest probability
#     index = int(np.argmax(probabilities))

#     label = class_names[index]

#     confidence = float(probabilities[index]) * 100

#     return label, round(confidence, 2)



import json
import numpy as np
from django.conf import settings


# Model file paths
MODEL_PATH = (
    settings.BASE_DIR
    / "ml_model"
    / "saved_models"
    / "mobilenetv2.keras"
)

CLASSES_PATH = (
    settings.BASE_DIR
    / "ml_model"
    / "saved_models"
    / "class_names.json"
)


# Cached model and class names
_model = None
_class_names = None


def load_model():
    global _model, _class_names

    # Load model only once
    if _model is None:

        # Check whether model files exist
        if not MODEL_PATH.exists() or not CLASSES_PATH.exists():
            raise FileNotFoundError(
                "CNN model files not found. "
                "Check mobilenetv2.keras and class_names.json."
            )

        import tensorflow as tf

        # Load trained CNN model
        loaded_model = tf.keras.models.load_model(MODEL_PATH)

        # Load class names
        with open(CLASSES_PATH, "r", encoding="utf-8") as file:
            loaded_classes = json.load(file)

        # Verify model output and class count
        if loaded_model.output_shape[-1] != len(loaded_classes):
            raise ValueError(
                "Model output count does not match class names."
            )

        # Cache model and classes
        _model = loaded_model
        _class_names = loaded_classes

    return _model, _class_names


def predict_image(image_path):
    import tensorflow as tf

    # Load trained model
    model, class_names = load_model()

    # Load image and resize to 224 x 224
    img = tf.keras.utils.load_img(
        image_path,
        target_size=(224, 224),
        color_mode="rgb"
    )

    # Convert image into NumPy array
    image_array = tf.keras.utils.img_to_array(img)

    # Add batch dimension
    image_array = np.expand_dims(image_array, axis=0)

    # Model already contains MobileNetV2 preprocessing
    probabilities = model.predict(
        image_array,
        verbose=0
    )[0]

    # Find the class with highest probability
    predicted_index = int(np.argmax(probabilities))

    # Get predicted class name
    predicted_label = class_names[predicted_index]

    # Calculate confidence percentage
    confidence = float(probabilities[predicted_index]) * 100

    return predicted_label, round(confidence, 2)

