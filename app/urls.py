from django.urls import path
from . import views

urlpatterns = [
    path("", views.my_index, name="index"),
    path("about", views.my_about, name="about"),
    path("settings", views.my_settings, name="settings"),
    path("image/<str:img>", views.my_image, name="imge"),
    path("page2", views.my_s, name="page2"),
    path("page3", views.my_t, name="page3"),
    path("page4", views.my_img, name="imagePage"),
    path("add/<int:a>/<int:b>", views.addd, name="add"),
    path("intro/<str:name>/<int:age>", views.my_intro, name="intro"),
    path("myform", views.my_form, name="myform"),
    path("submitmyform", views.my_formsubmitted, name="submitmyform"),
]