from django.contrib.auth import get_user_model
from django.shortcuts import render
from django.contrib.auth.views import LoginView
from django.views.generic import CreateView
from django.urls import reverse_lazy
from django.contrib.auth.views import LogoutView
from django.contrib.auth.forms import UserCreationForm
# Create your views here.

class LoginUser(LoginView):

    template_name = "accounts/login.html"
    redirect_authenticated_user = "/todo/"        
    
    
class LogoutUser(LogoutView):

    next_page = "accounts:login"

    
class SignupUser(CreateView):

    model = get_user_model()

    form_class = UserCreationForm

    template_name = "accounts/signup.html"

    success_url = reverse_lazy(
        "accounts:login"
    )