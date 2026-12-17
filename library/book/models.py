from django.conf import settings
from django.contrib.auth.models import user
from django.forms import models

# Create your models here.

class Book(models.Model):
    name = models.CharField(max_length=100)
    author = models.CharField()
    price = models.FloatField()
    
    
def __str__(self):
    return self.name

class Task(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    completed = models.ForeignKey(user, on_delete=models.CASCADE)
