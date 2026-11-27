# # import cv2
# # import numpy as np

# # def segment_leaf(image_bgr, output_path):
# #     # Basic HSV mask. This is a starting method, not a universal leaf detector.
# #     hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)
# #     lower_green = np.array([20, 25, 20], dtype=np.uint8)
# #     upper_green = np.array([100, 255, 255], dtype=np.uint8)
# #     mask = cv2.inRange(hsv, lower_green, upper_green)

# #     # Remove small holes/noise and retain the largest connected region.
# #     kernel = np.ones((5, 5), np.uint8)
# #     mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel)
# #     mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel)
# #     count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, 8)
# #     if count > 1:
# #         largest = 1 + np.argmax(stats[1:, cv2.CC_STAT_AREA])
# #         mask = np.where(labels == largest, 255, 0).astype("uint8")

# #     segmented = cv2.bitwise_and(image_bgr, image_bgr, mask=mask)
# #     if not cv2.imwrite(str(output_path), segmented):
# #         raise ValueError("Could not save the segmented image.")
# #     return segmented, mask



# import cv2
# import numpy as np


# def segment_leaf(image_bgr, output_path):

#     # Check whether the input image is valid
#     if image_bgr is None or image_bgr.size == 0:
#         raise ValueError("Invalid input image for segmentation.")

#     # Convert BGR image into HSV color space
#     hsv = cv2.cvtColor(
#         image_bgr,
#         cv2.COLOR_BGR2HSV
#     )

#     # Define green color range
#     lower_green = np.array(
#         [20, 25, 20],
#         dtype=np.uint8
#     )

#     upper_green = np.array(
#         [100, 255, 255],
#         dtype=np.uint8
#     )

#     # Create binary mask
#     mask = cv2.inRange(
#         hsv,
#         lower_green,
#         upper_green
#     )

#     # Morphological operations
#     kernel = np.ones((5, 5), np.uint8)

#     # Remove small noise
#     mask = cv2.morphologyEx(
#         mask,
#         cv2.MORPH_OPEN,
#         kernel
#     )

#     # Fill small holes
#     mask = cv2.morphologyEx(
#         mask,
#         cv2.MORPH_CLOSE,
#         kernel
#     )

#     # Find connected components
#     count, labels, stats, centroids = (
#         cv2.connectedComponentsWithStats(
#             mask,
#             connectivity=8
#         )
#     )

#     # Retain the largest connected component
#     if count > 1:

#         largest = 1 + np.argmax(
#             stats[1:, cv2.CC_STAT_AREA]
#         )

#         mask = np.where(
#             labels == largest,
#             255,
#             0
#         ).astype(np.uint8)

#     # Apply mask to original image
#     segmented = cv2.bitwise_and(
#         image_bgr,
#         image_bgr,
#         mask=mask
#     )

#     # Save segmented image
#     if not cv2.imwrite(
#         str(output_path),
#         segmented
#     ):
#         raise ValueError(
#             "Could not save the segmented image."
#         )

#     return segmented, mask




import cv2
import numpy as np


def segment_leaf(image_bgr, output_path):

    if image_bgr is None or image_bgr.size == 0:
        raise ValueError("Invalid input image for segmentation.")

    height, width = image_bgr.shape[:2]
    hsv = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2HSV)

    # Detect green tissue and yellow/brown diseased tissue. GrabCut below
    # separates it from similarly coloured or uneven backgrounds.
    lower_green = np.array([25, 20, 20], dtype=np.uint8)
    upper_green = np.array([95, 255, 255], dtype=np.uint8)
    green_mask = cv2.inRange(hsv, lower_green, upper_green)

    blue, green, red = cv2.split(image_bgr)
    denominator = blue.astype(np.float32) + green.astype(np.float32) + red.astype(np.float32) + 1
    excess_green = (
        2 * green.astype(np.float32) - red.astype(np.float32) - blue.astype(np.float32)
    ) / denominator
    exg_mask = np.uint8((excess_green > 0.04) * 255)

    lower_disease = np.array([5, 35, 25], dtype=np.uint8)
    upper_disease = np.array([35, 255, 255], dtype=np.uint8)
    disease_mask = cv2.inRange(hsv, lower_disease, upper_disease)

    probable_foreground = cv2.bitwise_or(green_mask, exg_mask)
    probable_foreground = cv2.bitwise_or(probable_foreground, disease_mask)

    kernel = np.ones((3, 3), dtype=np.uint8)
    probable_foreground = cv2.morphologyEx(
        probable_foreground,
        cv2.MORPH_OPEN,
        kernel,
        iterations=1
    )

    gc_mask = np.full((height, width), cv2.GC_PR_BGD, dtype=np.uint8)

    border = max(2, int(round(min(height, width) * 0.04)))
    gc_mask[:border, :] = cv2.GC_BGD
    gc_mask[height-border:, :] = cv2.GC_BGD
    gc_mask[:, :border] = cv2.GC_BGD
    gc_mask[:, width-border:] = cv2.GC_BGD
    gc_mask[border:height-border, border:width-border] = cv2.GC_PR_FGD
    gc_mask[probable_foreground > 0] = cv2.GC_PR_FGD

    bg_model = np.zeros((1, 65), dtype=np.float64)
    fg_model = np.zeros((1, 65), dtype=np.float64)

    try:
        cv2.grabCut(
            image_bgr,
            gc_mask,
            None,
            bg_model,
            fg_model,
            iterations=5,
            mode=cv2.GC_INIT_WITH_MASK
        )
        mask = np.where(
            (gc_mask == cv2.GC_FGD) | (gc_mask == cv2.GC_PR_FGD),
            255,
            0
        ).astype(np.uint8)
    except cv2.error:
        mask = probable_foreground

    mask = cv2.morphologyEx(mask, cv2.MORPH_CLOSE, kernel, iterations=2)
    mask = cv2.morphologyEx(mask, cv2.MORPH_OPEN, kernel, iterations=1)

    # Remove tiny isolated background remnants, but keep small separated
    # disease areas rather than retaining only one connected component.
    count, labels, stats, _ = cv2.connectedComponentsWithStats(mask, connectivity=8)
    if count > 1:
        minimum_area = max(20, int(mask.shape[0] * mask.shape[1] * 0.002))
        mask = np.zeros_like(mask)
        for component_index in range(1, count):
            if stats[component_index, cv2.CC_STAT_AREA] >= minimum_area:
                mask[labels == component_index] = 255

    # Apply mask to the original image. Pixels outside the mask remain black,
    # matching standard segmented-image output.
    segmented = cv2.bitwise_and(
        image_bgr,
        image_bgr,
        mask=mask
    )

    if not cv2.imwrite(str(output_path), segmented):
        raise ValueError("Could not save segmented image.")

    return segmented, mask
