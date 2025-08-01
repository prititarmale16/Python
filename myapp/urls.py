from django.urls import path
from .views import login_view, home_view,Add_show,Add_Mea,Add_Order,login_view


urlpatterns = [
    path('', login_view, name='login'),
    path('home/', home_view, name='home'),
    path('Add_show/',Add_show,name='Add_show'),
    path('measure/',Add_Mea,name='measure'),
    path('order/',Add_Order,name='order'),
    
]