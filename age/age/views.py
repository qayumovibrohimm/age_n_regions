from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.


def check_age(request):
    # age = 20
    age = 15
    if age >= 18:
        return HttpResponse(f"Your age is {age} and can be verified.")
    else:
        return HttpResponse(f"You are {age} which is under 18.")