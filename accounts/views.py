from django.contrib.auth import get_user_model
from django.contrib.auth.views import LoginView, LogoutView
from django.urls import reverse_lazy
from django.views.generic import CreateView

from .forms import CustomAuthenticationForm, CustomUserCreationForm


class LoginUser(LoginView):
    template_name = "accounts/login.html"
    authentication_form = CustomAuthenticationForm
    redirect_authenticated_user = True  

    def get_success_url(self):
        return reverse_lazy("todo:list")  


class LogoutUser(LogoutView):
    next_page = reverse_lazy("accounts:login")


class SignupUser(CreateView):
    model = get_user_model()
    form_class = CustomUserCreationForm 
    template_name = "accounts/signup.html"
    success_url = reverse_lazy("accounts:login")