from django.core.files.images import ImageFile
from django.db import models

# Create your models here.
from django.db import models



class Device(models.Model):
    name = models.CharField("название устройства", max_length=255)
    description = models.TextField(" описание устройства")
    price = models.IntegerField("цена устройства")
    image = models.ImageField("Картинка")
    brand = models.CharField("производитель устройства", max_length=100)
    category = models.CharField("категория устройства (телефон, ноутбук, планшет, аксессуар)", max_length=200)

    def __str__(self):
        return self.name
