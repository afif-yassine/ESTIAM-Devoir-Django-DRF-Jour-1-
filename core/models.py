from django.db import models


# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=128)
    price = models.PositiveIntegerField(default=8)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name


class Order(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)
    customer_name = models.CharField(max_length=128)
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name="orders")
    quantity = models.PositiveIntegerField(default=1)

    def __str__(self):
        return f"Order #{self.id} - {self.customer_name}"
