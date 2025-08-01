from django.contrib import admin
from .models import Customer,Measurement,Order
@admin.register(Customer)
class UserAdmin(admin.ModelAdmin):
    list_display=('id','name','phone','address')
@admin.register(Measurement)
class UserAdmin(admin.ModelAdmin):
    list_display=('id','name','chest','waist','hips','inseam','neck','shoulder','arm_length')
@admin.register(Order)
class UserAdmin(admin.ModelAdmin):
    list_display=('id','name','order_date','total_cost')
    