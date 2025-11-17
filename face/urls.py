from django.urls import path
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("save-log/", views.save_log, name="save_log"),
]
