from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm , AuthenticationForm
from django.contrib import auth

# Create your views here.

def register(request):
    if request.method=='POST':
        form= UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    form = UserCreationForm()
    context={
        'form': form
    }
    return render(request,'accounts/register.html', context)


def login(request):
    if request.user.is_authenticated:
        print('The user is already logged in')
        return redirect('home')  # Redirect to home if the user is already logged in
    if request.method=='POST':
        form=AuthenticationForm(request,  data=request.POST)
        if form.is_valid():
            # Perform login logic here
            user = form.get_user()
            auth.login(request, user)
            
            return redirect('home')  # Redirect to a success page after login

    else:
        form= AuthenticationForm()
    context={
                'form': form
            }
    return render(request,'accounts/login.html', context)

    

def logout(request):
    auth.logout(request)
    return redirect('home')  # Redirect to a success page after logout