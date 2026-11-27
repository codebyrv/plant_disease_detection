# from pathlib import Path
# import tensorflow as tf

# IMAGE_SIZE = (224, 224)
# BATCH_SIZE = 16
# SEED = 42

# def load_datasets(data_root):
#     data_root = Path(data_root)
#     train = tf.keras.utils.image_dataset_from_directory(
#         data_root / "train", image_size=IMAGE_SIZE, batch_size=BATCH_SIZE,
#         label_mode="categorical", seed=SEED
#     )
#     val = tf.keras.utils.image_dataset_from_directory(
#         data_root / "validation", image_size=IMAGE_SIZE, batch_size=BATCH_SIZE,
#         label_mode="categorical", seed=SEED, shuffle=False
#     )
#     test = tf.keras.utils.image_dataset_from_directory(
#         data_root / "test", image_size=IMAGE_SIZE, batch_size=BATCH_SIZE,
#         label_mode="categorical", seed=SEED, shuffle=False
#     )
#     return train, val, test, train.class_names




from pathlib import Path
import tensorflow as tf

# Image configuration
IMAGE_SIZE = (224, 224)
BATCH_SIZE = 8
SEED = 42


def load_datasets(data_root):

    data_root = Path(data_root)

    # Load training dataset
    train = tf.keras.utils.image_dataset_from_directory(
        data_root / "train",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        seed=SEED,
        shuffle=True
    )

    # Load validation dataset
    val = tf.keras.utils.image_dataset_from_directory(
        data_root / "validation",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        seed=SEED,
        shuffle=False
    )

    # Load testing dataset
    test = tf.keras.utils.image_dataset_from_directory(
        data_root / "test",
        image_size=IMAGE_SIZE,
        batch_size=BATCH_SIZE,
        label_mode="categorical",
        seed=SEED,
        shuffle=False
    )

    # Get disease class names
    class_names = train.class_names

    return train, val, test, class_names
