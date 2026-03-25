from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
products = [
    {
        'id': 1,
        'name': 'Laptop',
        'price': 15000,
        'stock': 10,
        'description': 'Powerful laptop for work and gaming',
        'image': 'laptop.webp'
    },
    {
        'id': 2,
        'name': 'Phone',
        'price': 8000,
        'stock': 25,
        'description': 'Latest smartphone with great camera',
        'image': 'phone.webp'
    },
    {
        'id': 3,
        'name': 'Headphones',
        'price': 2000,
        'stock': 50,
        'description': 'Noise cancelling headphones',
        'image': 'headphone.webp'
    },
]
def index(request):
    return render(request, "products/index.html",{"products": products})

def details(request, id):
    product_found = filter(lambda product: product["id"] == id, products)
    product_found = list(product_found)
    if len(product_found) == 0:
        return HttpResponse("<h1 style='color:red'> No user found</h1>")

    product = product_found[0]
    return render(request, "products/profile.html",{"product": product})