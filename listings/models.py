from django.db import models
from vendors.models import Vendor
# Create your models here.


class Category(models.Model):
    name = models.CharField(max_length=80, unique=True)

    def __str__(self):
        return self.name


class Listing(models.Model):
    vendor = models.ForeignKey(
        Vendor,
        on_delete=models.CASCADE,
        related_name="listings"
    )
    categories = models.ManyToManyField(
        Category,
        related_name="listings"
    )
    title = models.CharField(max_length=200)
    price_gnf = models.PositiveIntegerField()
    is_published = models.BooleanField(default=False)

    def __str__(self):
        return self.title
