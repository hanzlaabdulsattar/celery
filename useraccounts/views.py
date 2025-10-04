from django.shortcuts import render

# Create your views here.
from django.http import JsonResponse

def login_user(request):
    return JsonResponse({"message": "Login endpoint working!"})
