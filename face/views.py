from django.http import JsonResponse
from .models import DetectionLog
from django.shortcuts import render
import json

def save_log(request):
    if request.method == "POST":
        data = json.loads(request.body.decode("utf-8"))

        DetectionLog.objects.create(
            detected_class=data.get("detected_class"),
            confidence=data.get("confidence"),
            camera_name=data.get("camera_name")
        )
        return JsonResponse({"status": "ok"})

    return JsonResponse({"status": "invalid"}, status=400)
def index(request):
    return render(request, "face/index.html")
