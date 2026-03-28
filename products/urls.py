# from django.urls import path
# from products.views import  (details, index )
# # you define name for each url , you can use this name, in views, models, in template pages ..
# urlpatterns = [
#     path('<int:id>', details, name='products.details'),
#     path('index', index, name='products.index'),
# ]

 # path('admin/', admin.site.urls),
    # path('products/', include('products.urls')),
    # path('contact/', include('contact.urls')),
    # path('about/', include('about.urls')),
      # path('', views.index, name='index'),
      # path('<int:id>/', views.details, name='details'),

# from django.contrib import admin
# from django.urls import path, include
# from . import views
# from products.views import  (details, index, create , delete, update)
# urlpatterns = [
  
#     path('<int:id>', details, name='products.profile'),
#     path('index', index, name='products.index'),
#     path('create', create, name='products.create'),
#     path('delete/<int:id>', delete, name='products.delete'),
#     path('update/<int:id>', update, name='products.update'),
# ]


from django.urls import path
from products.views import details, index, create, delete, update
from products.views import product_list, product_detail
urlpatterns = [
    path('index', index, name='products.index'),
    path('create', create, name='products.create'),
    path('<int:id>', details, name='products.profile'),
    path('delete/<int:id>', delete, name='products.delete'),
    path('update/<int:id>', update, name='products.update'),
    path('api/', product_list, name='api.products.list'),
    path('api/<int:id>', product_detail, name='api.products.detail'),
]
