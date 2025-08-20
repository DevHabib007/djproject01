from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def car(request):
    return HttpResponse('<h1>Welcome to Car Module</h1>') 