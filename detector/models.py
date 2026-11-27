from django.db import models

class Prediction(models.Model):
    original_image = models.ImageField(upload_to="leaf_images/")
    processed_image = models.ImageField(upload_to="processed_images/", blank=True, null=True)
    segmented_image = models.ImageField(upload_to="segmented_images/", blank=True, null=True)
    mask_image = models.ImageField(upload_to="masks/", blank=True, null=True)
    plant_name = models.CharField(max_length=100, blank=True)
    disease_name = models.CharField(max_length=150, blank=True)
    confidence = models.FloatField(default=0)
    is_healthy = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.disease_name or 'Pending prediction'} - {self.created_at:%Y-%m-%d %H:%M}"
