from django.urls import path
from . import views

urlpatterns = [
    path('<int:id>', views.show, name='category.show'),
    path('api/', views.category_list, name='api.category.list'),
    path('api/<int:id>', views.category_detail, name='api.category.detail'),
]