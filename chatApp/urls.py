from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("tempFiles", views.TempFiles, name="tempFiles"),
    path("test", views.test),
    path("chat", views.chatWithUser),
    path("sendSelectedFiles", views.selectedFiles)
]