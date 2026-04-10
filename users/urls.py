from tempfile import template

from  django.urls import path
from django.contrib.auth.views import LoginView
from .views import register

urlpatterns = [
    path('login/', LoginView.as_view(template_name = 'registration/login.html'), name = 'login'),
    path('register/', register, name='registration')
]