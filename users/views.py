from django.shortcuts import render
from django.http import HttpResponse
from django.utils import timezone

def user_index(request):
    return HttpResponse("Welcome to the User App!")

def current_time(request):
    now = timezone.localtime(timezone.now())
    return HttpResponse(f"Current time: {now}")


# Create your views here.
