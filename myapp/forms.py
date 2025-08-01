from django import forms
from .models import Customer,Measurement,Order
class CustomerRegistration(forms.ModelForm):
    class Meta:
        model=Customer
        fields=['name','phone','address']
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'phone':forms.TextInput(attrs={'class':'form-control'}),
            'address':forms.TextInput(attrs={'class':'form-control'})
            
        }
class MeasurementForm(forms.ModelForm):
    class Meta:
        model=Measurement
        fields=['name','chest','waist','hips','inseam','neck','shoulder','arm_length']
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'chest':forms.TextInput(attrs={'class':'form-control'}),
            'waist':forms.TextInput(attrs={'class':'form-control'}),
            'hips':forms.TextInput(attrs={'class':'form-control'}),
            'inseam':forms.TextInput(attrs={'class':'form-control'}),
            'neck':forms.TextInput(attrs={'class':'form-control'}),
            'shoulder':forms.TextInput(attrs={'class':'form-control'}),
            'arm_length':forms.TextInput(attrs={'class':'form-control'}), 
        }
class OrderForm(forms.ModelForm):
    class Meta:
        model=Order
        fields=['name','order_date','total_cost']
        widgets={
            'name':forms.TextInput(attrs={'class':'form-control'}),
            'order_date':forms.TextInput(attrs={'class':'form-control'}),
            'total_cost':forms.TextInput(attrs={'class':'form-control'}),
            
        }