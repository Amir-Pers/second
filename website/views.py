from django.shortcuts import render
from django.http import HttpResponse
from django.http import JsonResponse
from website.models import Contact
from website.forms import NameForm, CantactForm

def index_view(request):
    return render (request, 'website/index.html')

def about_view(request):
    return render (request, 'website/about.html')


def contact_view(request):
    if request.method == "POST":
        form = CantactForm(request.POST)
        if form.is_valid():
            form.save()

    form = CantactForm()
    return render (request, 'website/contact.html', {'form' : form})


def test_view(request):
    if request.method == "POST":
        form = CantactForm(request.POST)
        if form.is_valid():
            form.save()

    form = CantactForm()
   
    return render (request, 'test.html', {'form' : form})
