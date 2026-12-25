from django.db import models
from listings.models import Listing
# Create your models here.
class Order(models.Model):

    STATUS_CHOICES = [
        ("PENDING", "En attente"),
        ("CONFIRMED", "Confirmée"),
        ("DELIVERED", "Livrée"),
        ("CANCELLED", "Annulée"),
    ]

    customer_name = models.CharField(max_length=120)
    customer_phone = models.CharField(max_length=20)
    city = models.CharField(max_length=60)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default="PENDING"
    )
    created_at = models.DateTimeField(auto_now_add=True)

class OrderItem(models.Model):
    order = models.ForeignKey(
        Order,
        on_delete=models.CASCADE,
        related_name="items"
    )
    listing = models.ForeignKey(
        Listing,
        on_delete=models.PROTECT,
        related_name="order_items"
    )
    quantity = models.PositiveIntegerField(default=1)
    unit_price_gnf = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.listing.title} - {self.quantity}"
