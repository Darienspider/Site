from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader
from .models import Product

# Create your views here.
def home(request):
    products = Product.objects.all()
    template = loader.get_template('Store/store-home.html')
    context = {
        'title':'BeautifulPeople LLC Store',
        'available': [i for i in products]
    }
    
    return HttpResponse(template.render(context, request))