from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


regions = {
    "Andijan", "Bukhara", "Fergana", "Jizzakh", "Namangan", "Navoiy", "Qashqadaryo", "Samarkand",
    "Sirdaryo", "Surxondaryo", "Toshkent", "Xorazm"
}

def uzb_regions(request):
    # region_name = "Toshkent"
    region_name = "Shymkent"
    if region_name in regions:
        return HttpResponse(f"{region_name} is the region of Uzbekistan.")
    else:
        return HttpResponse(f"{region_name} is not in Uzbekistan.")