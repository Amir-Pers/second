from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
from django.http import JsonResponse
from website.models import Contact
from website.forms import NameForm, CantactForm, NewsletterForm
from django.contrib import messages

def index_view(request):
    return render (request, 'website/index.html')

def about_view(request):
    return render (request, 'website/about.html')


def contact_view(request):
    if request.method == "POST":
        form = CantactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.add_message(request, messages.SUCCESS, 'yout ticket submited successfully')
        else:
            messages.add_message(request, messages.ERROR, 'your ticket didnt sumbited')

    form = CantactForm()
    return render (request, 'website/contact.html', {'form' : form})


def newsletter_view(request):
    if request.method == 'POST':
        form = NewsletterForm(request.POST)
        if form.is_valid():
            form.save()
    return HttpResponseRedirect('/')

def test_view(request):
    if request.method == "POST":
        form = CantactForm(request.POST)
        if form.is_valid():
            form.save()

    form = CantactForm()
   
    return render (request, 'test.html', {'form' : form})
