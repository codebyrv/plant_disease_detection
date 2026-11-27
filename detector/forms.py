# from django import forms
# from .models import Prediction

# class LeafUploadForm(forms.ModelForm):
#     class Meta:
#         model = Prediction
#         fields = ["original_image"]

#     def clean_original_image(self):
#         image = self.cleaned_data["original_image"]
#         allowed = ["image/jpeg", "image/png"]
#         if image.content_type not in allowed:
#             raise forms.ValidationError("Upload a JPG or PNG image.")
#         if image.size > 8 * 1024 * 1024:
#             raise forms.ValidationError("Image must be 8 MB or smaller.")
#         return image



from django import forms
from .models import Prediction


class LeafUploadForm(forms.ModelForm):

    class Meta:
        model = Prediction
        fields = ["original_image"]

        widgets = {
            "original_image": forms.ClearableFileInput(
                attrs={
                    "class": "form-control",
                    "accept": ".jpg,.jpeg,.png"
                }
            )
        }

    def clean_original_image(self):
        image = self.cleaned_data["original_image"]

        allowed = ["image/jpeg", "image/png"]

        if image.content_type not in allowed:
            raise forms.ValidationError(
                "Upload a JPG or PNG image."
            )

        if image.size > 8 * 1024 * 1024:
            raise forms.ValidationError(
                "Image must be 8 MB or smaller."
            )

        return image