from django.contrib import admin
from django.urls import path
from salesapp import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', views.home),
    path('login/', views.login_page),
    path('about/', views.about_page),
    path('contact/', views.contact_page),
]
