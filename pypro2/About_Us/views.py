from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def about_us(request):
    return HttpResponse('<h1>Welcom to About Us Page!</h1>') 