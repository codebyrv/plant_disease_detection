# # from pathlib import Path
# # import uuid

# # from django.conf import settings
# # from django.contrib import messages
# # from django.shortcuts import get_object_or_404, redirect, render

# # from .forms import LeafUploadForm
# # from .models import Prediction
# # from .services.preprocessing import preprocess_image
# # from .services.segmentation import segment_leaf
# # from .services.prediction import predict_image
# # from .services.disease_info import get_disease_info

# # def home(request):
# #     return render(request, "home.html")

# # def upload_image(request):
# #     if request.method == "POST":
# #         form = LeafUploadForm(request.POST, request.FILES)
# #         if form.is_valid():
# #             prediction = form.save()
# #             try:
# #                 original_path = Path(prediction.original_image.path)
# #                 processed_dir = Path(settings.MEDIA_ROOT) / "processed_images"
# #                 segmented_dir = Path(settings.MEDIA_ROOT) / "segmented_images"
# #                 processed_dir.mkdir(parents=True, exist_ok=True)
# #                 segmented_dir.mkdir(parents=True, exist_ok=True)

# #                 processed_name = f"{uuid.uuid4().hex}.jpg"
# #                 segmented_name = f"{uuid.uuid4().hex}.jpg"
# #                 processed_path = processed_dir / processed_name
# #                 segmented_path = segmented_dir / segmented_name

# #                 processed = preprocess_image(original_path, processed_path)
# #                 segment_leaf(processed, segmented_path)

# #                 prediction.processed_image.name = f"processed_images/{processed_name}"
# #                 prediction.segmented_image.name = f"segmented_images/{segmented_name}"

# #                 # Predict using the processed image. If training is not ready,
# #                 # the record is retained and an informative message is shown.
# #                 label, confidence = predict_image(str(processed_path))
# #                 prediction.disease_name = label
# #                 prediction.confidence = confidence
# #                 prediction.is_healthy = "healthy" in label.lower()
# #                 prediction.plant_name = label.split("___")[0].replace("_", " ")
# #                 prediction.save()
# #                 return redirect("result", pk=prediction.pk)
# #             except Exception as error:
# #                 prediction.save()
# #                 messages.error(request, f"Image was uploaded, but prediction could not finish: {error}")
# #                 return redirect("result", pk=prediction.pk)
# #     else:
# #         form = LeafUploadForm()
# #     return render(request, "detector/upload.html", {"form": form})

# # def result(request, pk):
# #     prediction = get_object_or_404(Prediction, pk=pk)
# #     info = get_disease_info(prediction.disease_name) if prediction.disease_name else None
# #     return render(request, "detector/result.html", {"prediction": prediction, "info": info})

# # def history(request):
# #     records = Prediction.objects.all()
# #     return render(request, "detector/history.html", {"records": records})

# # def disease_details(request, pk):
# #     prediction = get_object_or_404(Prediction, pk=pk)
# #     info = get_disease_info(prediction.disease_name)
# #     return render(request, "detector/disease_details.html", {"prediction": prediction, "info": info})




# from pathlib import Path
# import uuid

# from django.conf import settings
# from django.contrib import messages
# from django.shortcuts import get_object_or_404, redirect, render

# from .forms import LeafUploadForm
# from .models import Prediction

# from .services.preprocessing import preprocess_image
# from .services.segmentation import segment_leaf
# from .services.prediction import predict_image
# from .services.disease_info import get_disease_info


# def get_plant_name(label):
#     """
#     Extract plant name from PlantVillage class labels.
#     """

#     if label.startswith("Pepper__bell"):
#         return "Pepper Bell"

#     if label.startswith("Potato"):
#         return "Potato"

#     if label.startswith("Tomato"):
#         return "Tomato"

#     # Fallback for other class names
#     return label.split("_")[0].replace("-", " ")


# def home(request):
#     return render(request, "home.html")


# def upload_image(request):

#     if request.method == "POST":

#         form = LeafUploadForm(request.POST, request.FILES)

#         if form.is_valid():

#             # Save uploaded image
#             prediction = form.save()

#             try:
#                 # Get original image path
#                 original_path = Path(prediction.original_image.path)

#                 # Create output directories
#                 processed_dir = Path(settings.MEDIA_ROOT) / "processed_images"
#                 segmented_dir = Path(settings.MEDIA_ROOT) / "segmented_images"

#                 processed_dir.mkdir(parents=True, exist_ok=True)
#                 segmented_dir.mkdir(parents=True, exist_ok=True)

#                 # Generate unique filenames
#                 processed_name = f"{uuid.uuid4().hex}.jpg"
#                 segmented_name = f"{uuid.uuid4().hex}.jpg"

#                 processed_path = processed_dir / processed_name
#                 segmented_path = segmented_dir / segmented_name

#                 # STEP 1: Image preprocessing
#                 processed_image = preprocess_image(
#                     original_path,
#                     processed_path
#                 )

#                 # STEP 2: Leaf segmentation
#                 segment_leaf(
#                     processed_image,
#                     segmented_path
#                 )

#                 # Save processed and segmented image paths
#                 prediction.processed_image.name = (
#                     f"processed_images/{processed_name}"
#                 )

#                 prediction.segmented_image.name = (
#                     f"segmented_images/{segmented_name}"
#                 )

#                 # STEP 3: CNN prediction
#                 # Use original image because the model was trained
#                 # on original PlantVillage images.
#                 label, confidence = predict_image(
#                     str(original_path)
#                 )

#                 # STEP 4: Store prediction details
#                 prediction.disease_name = label
#                 prediction.plant_name = get_plant_name(label)
#                 prediction.confidence = confidence

#                 prediction.is_healthy = (
#                     "healthy" in label.lower()
#                 )

#                 prediction.save()

#                 messages.success(
#                     request,
#                     "Image processed and prediction completed successfully."
#                 )

#                 return redirect("result", pk=prediction.pk)

#             except Exception as error:

#                 # Keep uploaded image record even if processing fails
#                 prediction.save()

#                 messages.error(
#                     request,
#                     f"Prediction could not be completed: {error}"
#                 )

#                 return redirect("result", pk=prediction.pk)

#     else:
#         form = LeafUploadForm()

#     return render(
#         request,
#         "detector/upload.html",
#         {"form": form}
#     )


# def result(request, pk):

#     prediction = get_object_or_404(
#         Prediction,
#         pk=pk
#     )

#     info = None

#     if prediction.disease_name:
#         info = get_disease_info(
#             prediction.disease_name
#         )

#     return render(
#         request,
#         "detector/result.html",
#         {
#             "prediction": prediction,
#             "info": info
#         }
#     )


# def history(request):

#     records = Prediction.objects.all().order_by("-created_at")

#     return render(
#         request,
#         "detector/history.html",
#         {
#             "records": records
#         }
#     )


# def disease_details(request, pk):

#     prediction = get_object_or_404(
#         Prediction,
#         pk=pk
#     )

#     info = get_disease_info(
#         prediction.disease_name
#     )

#     return render(
#         request,
#         "detector/disease_details.html",
#         {
#             "prediction": prediction,
#             "info": info
#         }
#     )




from pathlib import Path
import uuid
import cv2

from django.conf import settings
from django.contrib import messages
from django.shortcuts import get_object_or_404, redirect, render

from .forms import LeafUploadForm
from .models import Prediction

from .services.preprocessing import preprocess_image
from .services.segmentation import segment_leaf
from .services.prediction import predict_image
from .services.disease_info import get_disease_info


def get_plant_name(label):
    if label.startswith("Pepper__bell"):
        return "Pepper Bell"
    if label.startswith("Potato"):
        return "Potato"
    if label.startswith("Tomato"):
        return "Tomato"

    return label.split("_")[0].replace("-", " ")


def home(request):
    return render(request, "home.html")


def upload_image(request):

    if request.method == "POST":

        form = LeafUploadForm(request.POST, request.FILES)

        if form.is_valid():

            prediction = form.save()

            try:
                # Get uploaded image path
                original_path = Path(prediction.original_image.path)

                # Create media directories
                processed_dir = Path(settings.MEDIA_ROOT) / "processed_images"
                segmented_dir = Path(settings.MEDIA_ROOT) / "segmented_images"
                mask_dir = Path(settings.MEDIA_ROOT) / "masks"

                processed_dir.mkdir(parents=True, exist_ok=True)
                segmented_dir.mkdir(parents=True, exist_ok=True)
                mask_dir.mkdir(parents=True, exist_ok=True)

                # Generate unique filenames
                processed_name = f"{uuid.uuid4().hex}.jpg"
                segmented_name = f"{uuid.uuid4().hex}.jpg"
                mask_name = f"{uuid.uuid4().hex}.png"

                processed_path = processed_dir / processed_name
                segmented_path = segmented_dir / segmented_name
                mask_path = mask_dir / mask_name

                # STEP 1: Image preprocessing
                processed_image = preprocess_image(
                    original_path,
                    processed_path
                )

                # STEP 2: Leaf segmentation
                segmented_image, mask = segment_leaf(
                    processed_image,
                    segmented_path
                )

                # STEP 3: Save binary segmentation mask
                if not cv2.imwrite(str(mask_path), mask):
                    raise ValueError("Could not save segmentation mask.")

                # Store processed and segmented image paths
                prediction.processed_image.name = (
                    f"processed_images/{processed_name}"
                )

                prediction.segmented_image.name = (
                    f"segmented_images/{segmented_name}"
                )
                prediction.mask_image.name = f"masks/{mask_name}"

                # STEP 4: CNN prediction
                # Use original image because the model was trained
                # using original PlantVillage images.
                label, confidence = predict_image(
                    str(original_path)
                )

                # STEP 5: Store prediction results
                prediction.disease_name = label
                prediction.plant_name = get_plant_name(label)
                prediction.confidence = confidence
                prediction.is_healthy = (
                    "healthy" in label.lower()
                )

                prediction.save()

                messages.success(
                    request,
                    "Image processing and prediction completed successfully."
                )

                return redirect("result", pk=prediction.pk)

            except Exception as error:

                messages.error(
                    request,
                    f"Prediction could not be completed: {error}"
                )

                return redirect("result", pk=prediction.pk)

    else:
        form = LeafUploadForm()

    return render(
        request,
        "detector/upload.html",
        {"form": form}
    )


def result(request, pk):

    prediction = get_object_or_404(Prediction, pk=pk)

    info = None

    if prediction.disease_name:
        info = get_disease_info(prediction.disease_name)

    return render(
        request,
        "detector/result.html",
        {
            "prediction": prediction,
            "info": info
        }
    )


def history(request):

    records = Prediction.objects.all().order_by("-created_at")

    return render(
        request,
        "detector/history.html",
        {"records": records}
    )


def disease_details(request, pk):

    prediction = get_object_or_404(Prediction, pk=pk)

    info = get_disease_info(prediction.disease_name)

    return render(
        request,
        "detector/disease_details.html",
        {
            "prediction": prediction,
            "info": info
        }
    )
