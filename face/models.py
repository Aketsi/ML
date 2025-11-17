from django.db import models

class DetectionLog(models.Model):
    timestamp = models.DateTimeField(auto_now_add=True)
    detected_class = models.CharField(max_length=100)
    confidence = models.FloatField()
    camera_name = models.CharField(max_length=100, blank=True, null=True)

    def __str__(self):
        return f"{self.timestamp} - {self.detected_class} ({self.confidence}%)"
