# from django.db import models

# class Employee(models.Model):
#     name = models.CharField(max_length=100)
#     shop_location = models.CharField(max_length=100)

# class Product(models.Model):
#     name = models.CharField(max_length=100)
#     price = models.FloatField()

# class Sale(models.Model):
#     employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField()
#     date = models.DateTimeField(auto_now_add=True)

from django.db import models

class Employee(models.Model):
    name = models.CharField(max_length=100)
    shop_location = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.shop_location})"

class Product(models.Model):
    name = models.CharField(max_length=100)
    price = models.FloatField()

    def __str__(self):
        return self.name

class Sale(models.Model):
    employee = models.ForeignKey(Employee, on_delete=models.CASCADE)
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()
    date = models.DateTimeField(auto_now_add=True)
