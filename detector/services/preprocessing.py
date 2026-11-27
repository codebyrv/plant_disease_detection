# import cv2
# import numpy as np

# def preprocess_image(image_path, output_path):
#     # Read the uploaded image in BGR format.
#     image = cv2.imread(str(image_path))
#     if image is None:
#         raise ValueError("Could not read the uploaded image.")

#     # Resize to the CNN input size.
#     resized = cv2.resize(image, (224, 224))

#     # Reduce small image noise.
#     denoised = cv2.medianBlur(resized, 3)

#     # Improve local contrast on the luminance channel.
#     lab = cv2.cvtColor(denoised, cv2.COLOR_BGR2LAB)
#     l_channel, a_channel, b_channel = cv2.split(lab)
#     clahe = cv2.createCLAHE(clipLimit=2.0, tileGridSize=(8, 8))
#     enhanced_l = clahe.apply(l_channel)
#     enhanced = cv2.merge((enhanced_l, a_channel, b_channel))
#     result = cv2.cvtColor(enhanced, cv2.COLOR_LAB2BGR)

#     if not cv2.imwrite(str(output_path), result):
#         raise ValueError("Could not save the processed image.")
#     return result



import cv2
import numpy as np


def preprocess_image(image_path, output_path):

    # Read uploaded image in BGR format
    image = cv2.imread(str(image_path))

    if image is None:
        raise ValueError("Could not read the uploaded image.")

    # Resize image to 224 x 224
    resized = cv2.resize(
        image,
        (224, 224),
        interpolation=cv2.INTER_AREA
    )

    # Reduce image noise using median filtering
    denoised = cv2.medianBlur(resized, 3)

    # Convert BGR image to LAB color space
    lab = cv2.cvtColor(
        denoised,
        cv2.COLOR_BGR2LAB
    )

    # Split LAB channels
    l_channel, a_channel, b_channel = cv2.split(lab)

    # Apply CLAHE to improve local contrast
    clahe = cv2.createCLAHE(
        clipLimit=2.0,
        tileGridSize=(8, 8)
    )

    enhanced_l = clahe.apply(l_channel)

    # Merge enhanced channels
    enhanced = cv2.merge((
        enhanced_l,
        a_channel,
        b_channel
    ))

    # Convert LAB back to BGR
    result = cv2.cvtColor(
        enhanced,
        cv2.COLOR_LAB2BGR
    )

    # Save processed image
    if not cv2.imwrite(str(output_path), result):
        raise ValueError("Could not save the processed image.")

    return result
