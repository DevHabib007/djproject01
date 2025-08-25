from django.db import models

# Create your models here.
class Teacher(models.Model):
    tid = models.IntegerField(primary_key=True)
    name = models.CharField(max_length=100)
    subject = models.CharField(max_length=100)
    bio = models.TextField()

