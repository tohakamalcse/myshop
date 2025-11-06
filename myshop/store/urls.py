from django.urls import path
from . import views

urlpatterns = [
    path('', views.landing, name='landing'),
    path('cart/', views.cart, name='cart'),
    path('checkout/', views.checkout, name='checkout'),
    path('about/', views.about, name='about'),
]
