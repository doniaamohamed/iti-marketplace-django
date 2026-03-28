
# Create your views here.
from django.shortcuts import render, get_object_or_404
from category.models import category
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import categorySerializer as categoryModelSerializer
def show(request, id ):
    cat = get_object_or_404(category, id=id)
    return render(
        request,
        'category/show.html',
        context={'category': cat},
    )

@api_view(['GET', 'POST'])
def category_list(request):
    if request.method == 'POST':
        serializer = categoryModelSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    categorys = category.objects.all()
    serializer = categoryModelSerializer(categorys, many=True)
    return Response(serializer.data)

@api_view(['GET', 'PUT', 'DELETE'])
def category_detail(request, id):
    cat = get_object_or_404(category, pk=id)
    
    if request.method == 'GET':
        return Response(categoryModelSerializer(cat).data)
    
    elif request.method == 'PUT':
        serializer = categoryModelSerializer(cat, data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    elif request.method == 'DELETE':
        cat.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)
