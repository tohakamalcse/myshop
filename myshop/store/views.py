from django.shortcuts import render

PRODUCTS = [
    {'id':1,'name':'Laptop','price':799},
    {'id':2,'name':'Smartphone','price':499},
    {'id':3,'name':'Headphones','price':99},
    {'id':4,'name':'Backpack','price':49},
    {'id':5,'name':'Watch','price':199},
    {'id':6,'name':'Sunglasses','price':149},
]

def landing(request):
    return render(request, 'store/landing.html', {'products': PRODUCTS})

def cart(request):
    return render(request, 'store/cart.html', {'products': PRODUCTS})

def checkout(request):
    return render(request, 'store/checkout.html')

def about(request):
    return render(request, 'store/about.html')
