from django.shortcuts import render
from django.http import HttpResponse
from django.template import loader

# Create your views here.
def home(request):
    template = loader.get_template('mainHTML.html')
    context = {
        'title':'BeautifulPeople LLC',

    }
    
    return HttpResponse(template.render(context, request))