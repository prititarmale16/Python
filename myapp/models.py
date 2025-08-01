from django.db import models

class Customer(models.Model):
    name=models.CharField(max_length=70)
    phone=models.CharField(max_length=12)
    address=models.TextField()
class Measurement(models.Model):
    name=models.CharField(max_length=70)
    chest=models.CharField(max_length=20)
    waist=models.CharField(max_length=20)
    hips=models.CharField(max_length=20)
    inseam=models.CharField(max_length=20)
    neck=models.CharField(max_length=20)
    shoulder=models.CharField(max_length=20)
    arm_length=models.CharField(max_length=20)
class Order(models.Model):
    name=models.CharField(max_length=70)
    order_date=models.DateField()
    total_cost=models. CharField(max_length=20)