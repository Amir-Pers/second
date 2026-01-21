from django.shortcuts import render,redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.urls import reverse
from .forms import EmailOrUsernameAuthenticationForm

# Create your views here.
def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == "POST":
        form = EmailOrUsernameAuthenticationForm(request=request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, 'logedin sussecfully ✅')
            return redirect('/')

        else:
            messages.error(request, 'wrong username or password ❌')

    else:
        form = EmailOrUsernameAuthenticationForm()

    return render(request, 'accounts/login.html', {'form': form})
@login_required
def logout_view(request):
    logout(request)
    return redirect('/')

def signup_view(request):
    if not request.user.is_authenticated:
        if request.method == 'POST':
            form = UserCreationForm(request.POST)
            if form.is_valid:
                form.save()
                return redirect('/')
        form = UserCreationForm()
        context = {'form': form }
        return render(request, 'accounts/signup.html', context)
    else:
        return redirect('/')