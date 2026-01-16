from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from blog.models import Post

def index_view(request):
    return render (request, 'website/index.html')

def about_view(request):
    return render (request, 'website/about.html')

def contact_view(request):
    return render (request, 'website/contact.html')
