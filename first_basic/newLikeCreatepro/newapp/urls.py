from django.urls import path, include
from . import views

urlpatterns = [
    path("", views.index, name="index"),
    path("home/", views.Home, name="home"),
    path("contact/", views.Contact, name="contact"),
    path("contact/success/", views.ContactSuccess, name="contact-success"),
]
