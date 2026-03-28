
from django.shortcuts import render, get_object_or_404, redirect
from django.http import HttpResponse
from category.models import category as Category
from products.models import product as Product
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import ProductSerializer as ProductModelSerializer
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
    # return render(request, "products/index.html",{"products": products})
    products = Product.objects.all()
    # send information of all products to the index.html
    return render(request, "products/index.html",
                  context={'name': "noha",
                           "products": products})


def details(request, id):
    # product_found = filter(lambda product: product["id"] == id, products)
    # product_found = list(product_found)
    # if len(product_found) == 0:
    #     return HttpResponse("<h1 style='color:red'> No user found</h1>")

    # product = product_found[0]
    # return render(request, "products/profile.html",{"product": product})
     product= get_object_or_404(Product, pk=id)
     return render(request, "products/profile.html",
                  context={"product": product})

def create(request):
    categorys = Category.objects.all()
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        price = request.POST.get("price", "").strip()
        stock = request.POST.get("stock", "").strip()
        description = request.POST.get("description", "").strip()
        # If image input is type="file", Django provides it via request.FILES.
        image = request.FILES.get("image")
        # image = image_file.name if image_file else request.POST.get("image", "").strip()

        category_id = request.POST.get("category")  ## this is the id of the dept ??
        ## in django category must a model object -->
        category = Category.objects.filter(pk=category_id).first()


        product = Product(
            name=name,
            price=float(price) if price else 0,
            stock=int(stock) if stock else 0,
            description=description or None,
            image=image or None,
            category = category or None
        )
        product.save()
        return redirect(product.show_url)

    return render(request, "products/create.html",
                  context={"categorys": categorys})


def delete(request, id):
    product= get_object_or_404(Product, pk=id)
    product.delete() # delete from products_product where id = id;
    return redirect('products.index')

def update(request, id):
    product = get_object_or_404(Product, pk=id)
    categories = Category.objects.all()
    if request.method == "POST":
        name = request.POST.get("name", "").strip()
        price = request.POST.get("price", "").strip()
        stock = request.POST.get("stock", "").strip()
        description = request.POST.get("description", "").strip()
        image = request.FILES.get("image")
        category_id = request.POST.get("category")
        category = Category.objects.filter(pk=category_id).first()

        product.name = name
        product.price = float(price) if price else 0
        product.stock = int(stock) if stock else 0
        product.description = description or None
        product.category = category or None
        product.image = image or None
        product.save()
        return redirect(product.show_url)

    return render(request, "products/update.html", {"product": product, "categories": categories})




@api_view(['GET', 'POST'])
def product_list(request):
    if request.method == 'POST':
        serializer = ProductModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    products = Product.objects.all()
    serializer = ProductModelSerializer(products, many=True)
    return Response(serializer.data)


@api_view(['GET', 'PUT', 'DELETE'])
def product_detail(request, id):
    pro = get_object_or_404(Product, pk=id)
    
    if request.method == 'GET':
        return Response(ProductModelSerializer(pro).data)
    
    elif request.method == 'PUT':
        serializer = ProductModelSerializer(pro, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        pro.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
