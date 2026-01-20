"""
URL configuration for Proyecto1 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from HolaMundo import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('hola/', views.hola_mundo), #indicamos que la vista la queremos mostrar en esa
# ruta, añadimos a la lista de url, la nuestra, con hola, como nombre de ruta, y nuestro
# nombre de vista.
    path('otromas/',views.home),
    path('authors/', views.authors),
    path('books/', views.books),
    path('author_create/', views.author_create), # type: ignore
    path('author_update/<int:pk>/', views.author_update), # type: ignore
    path ('author_delete/<int:pk>/', views.author_delete), # type: ignore
    path ('book_create/',views.book_create), # type: ignore
    path ('book_update/<int:pk>/',views.book_update), # type: ignore
    path ('book_delete/<int:pk>/',views.book_delete), # type: ignore
]
