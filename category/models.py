from django.db import models

# Create your models here.
from django.shortcuts import reverse
class category(models.Model):
    name = models.CharField(max_length=100)
    logo = models.ImageField(upload_to="categories/images", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True) 


    def __str__(self):
        return f'{self.name}'

