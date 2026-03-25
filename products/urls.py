# from django.urls import path
# from products.views import  (details, index )
# # you define name for each url , you can use this name, in views, models, in template pages ..
# urlpatterns = [
#     path('<int:id>', details, name='products.details'),
#     path('index', index, name='products.index'),
# ]


# from django.contrib import admin
from django.urls import path, include
from . import views

urlpatterns = [
    # path('admin/', admin.site.urls),
    # path('products/', include('products.urls')),
    # path('contact/', include('contact.urls')),
    # path('about/', include('about.urls')),
      path('', views.index, name='index'),
      path('<int:id>/', views.details, name='details'),
]

