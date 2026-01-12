from django.db import models
class CarSale(models.Model):
    brand = models.CharField(max_length=100)
    model = models.CharField(max_length=100)
    year = models.IntegerField()
    price = models.FloatField()
    quantity = models.IntegerField()
    def __str__(self):
        return f"{self.brand} {self.model}"
