from django.contrib import admin
from .models import Prediction

@admin.register(Prediction)
class PredictionAdmin(admin.ModelAdmin):
    list_display = ("id", "plant_name", "disease_name", "confidence", "is_healthy", "created_at")
    list_filter = ("is_healthy", "created_at")
    search_fields = ("plant_name", "disease_name")
