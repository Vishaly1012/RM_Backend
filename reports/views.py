from django.shortcuts import render 
from django.http import HttpResponse

# Create your views here.

def index(request):
    http_response = HttpResponse("Hello, World!")
    return http_response

    