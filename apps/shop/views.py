from django.shortcuts import render

from shop.models import Product


def home_page_view(request):
   return render(request, template_name='shop/pages/index.html')


def product_list_view(request):
   products = Product.objects.all()
   return render(
      request, 
      template_name='shop/pages/product_list.html', 
      context={'products' : products}
      )
