from django.contrib import admin
from django.urls import path
from wardrobe import views
from django.contrib.auth import views as auth_views
app_name='wardrobe'
urlpatterns = [
    path('admin/', admin.site.urls),
    path('home', views.home, name='home'),
    path('products/', views.product_list, name='product_list'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'), 
    path('login/', auth_views.LoginView.as_view(template_name='wardrobe/login.html'), name='login'),
    path('logout/', views.cust_logout, name='logout'),
    path('',views.register,name='register'), # NEW
]

