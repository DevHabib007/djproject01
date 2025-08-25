from django.http import HttpResponse
from django.shortcuts import render
from .models import Teacher
# Create your views here.
def about_us(request):
    return render(request,'about/about.html') 

def teacher_info(request):
    teachers = Teacher.objects.all()
    return render(request, 'about/teacher_info.html', {'teachers': teachers})
