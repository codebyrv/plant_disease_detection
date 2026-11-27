from django.db.models import Count
from django.shortcuts import render
from detector.models import Prediction

def dashboard(request):
    total = Prediction.objects.count()
    healthy = Prediction.objects.filter(is_healthy=True).count()
    diseased = Prediction.objects.filter(is_healthy=False, disease_name__gt="").count()
    distribution = (
        Prediction.objects.exclude(disease_name="")
        .values("disease_name")
        .annotate(total=Count("id"))
        .order_by("-total")[:10]
    )
    labels = [item["disease_name"] for item in distribution]
    values = [item["total"] for item in distribution]
    return render(request, "dashboard/dashboard.html", {
        "total": total,
        "healthy": healthy,
        "diseased": diseased,
        "labels": labels,
        "values": values,
    })
