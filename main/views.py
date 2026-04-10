from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from django.views.generic import DetailView
from .models import Device
from .form import DeviceModelForm
from django.core.paginator import Paginator

# Create your views here.

def main(req):
    data = Device.objects.all()
    return render(req, 'main.html', {"data":data})

def form_device(request):
    if request.method == "POST":
        form = DeviceModelForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('/devices/')
    else:
        form = DeviceModelForm
    return render(request, 'form.html', {'form':form})

def my_view(request):
    my_queryset = Device.objects.all()
    print(my_queryset)
    paginator = Paginator(my_queryset, 10)  # показывать 25 объектов на странице
    page = request.GET.get('page')  # получить текущую страницу из параметров URL
    my_objects = paginator.get_page(page)
    print(my_objects)
    return render(request, 'main.html', {'my_paginator': my_objects})


class DeviceDetailView(DetailView):
    model = Device
    template_name = 'details.html'
    context_object_name = 'device_item'


