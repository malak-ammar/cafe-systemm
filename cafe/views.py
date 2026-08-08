from django.shortcuts import render
from.models import product
def products(request):
    products=product.objects.all()
    context={
        "products":products
    }
    return render(request,"cafe/prod.html",context)

# Create your views here.
