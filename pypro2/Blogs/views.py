from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def blogs(request):
    return HttpResponse('<h1>Welcom to Blogs Page!</h1>') 