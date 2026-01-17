"""
URL configuration for my_django_app project.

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
from warungproject import views 

urlpatterns = [
    path('admin/', admin.site.urls),
    
    # Path Utama
    path('', views.index, name='index'),
    path('home/', views.index, name='home'),
    path('keuangan/', views.keuangan, name='keuangan'),
    path('gallery/', views.gallery, name='gallery'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('form/', views.form_input, name='form_input'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
]