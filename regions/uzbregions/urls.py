from django.contrib import admin
from django.urls import path
from . import views


urlpatterns = [
    path("regs/", views.uzb_regions,  name='uzb_regions'),
]