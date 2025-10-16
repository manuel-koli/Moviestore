from django.shortcuts import render

# Create your views here.

def index(request):
    return render(request, 'movieapp/index.html')

def about(request):
    template_data = {}
    template_data['title'] = 'about'
    return render(request, 
                  'movieapp/about.html',
                  {'template_data' : template_data})
