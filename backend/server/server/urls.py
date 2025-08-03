"""
URL configuration for server project.
"""

from django.contrib import admin
from django.urls import path
from . import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('products/', views.products, name='products'),
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    
    # Cart Management
    path('cart/add/', views.cart_add, name='cart_add'),
    path('cart/view/', views.cart_view, name='cart_view'),
    path('cart/update/', views.cart_update, name='cart_update'),
    path('cart/remove/', views.cart_remove, name='cart_remove'),
    path('cart/clear/', views.cart_clear, name='cart_clear'),
    
    # Order Management
    path('orders/create/', views.create_order, name='create_order'),
    path('orders/history/', views.order_history, name='order_history'),
    path('orders/<int:order_id>/', views.order_detail, name='order_detail'),
]