from .views import my_view, DeviceDetailView, form_device
from django.urls import path

urlpatterns = [
  path('', my_view, name='main'),
  path('add/', form_device, name='add_device'),
  path('device/<int:pk>/',DeviceDetailView.as_view(), name='detail_device')
]
