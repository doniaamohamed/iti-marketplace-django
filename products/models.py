from django.db import models

# Create your models here.
from django.shortcuts import reverse
from category.models import category



"""
    name,  (varchar)
    email,  (varchar)
    grade, (int)
    image, (varchar)
    gender, (varchar , enum)
    age  (int)
    
    models.model => import provide datatypes --> 
    match needed datatypes in mysql 
       id,stock,  price , description,
       created_at, updated_at, name, image  (use media files)

"""
class product(models.Model):
    
    stock= models.IntegerField(default=0)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    description = models.TextField(null=True, blank=True)
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to="products/images", null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True, null=True)
    updated_at = models.DateTimeField(auto_now=True, null=True)
    # define relation, you need to add category to the products table ??
    category=  models.ForeignKey(category, on_delete=models.CASCADE, null=True, blank=True,
                                   related_name="products")
    
  

    def __str__(self):
        # represent how object will be printed , return with string ?
        return f'{self.name}'

    @property
    def image_url(self):
        # return f'products/images/{self.image}'
        return f'/media/{self.image}'


    @property
    def show_url(self):
        return reverse("products.profile", args=[self.id])

    @property
    def delete_url(self):
        return reverse("products.delete", args=[self.id])