from django.contrib import admin
from django.urls import path
from.import views

urlpatterns = [

    path('get_userRegister/',views.get_userRegister),
    path('add_userRegister/',views.add_userRegister),
    path('userlogin/',views.userlogin),
    path('add_fuelRegister/',views.add_fuelRegister),
    path('get_fuelRegister/',views.get_fuelRegister),
    path('fuel_login/',views.fuel_login),
    path('get_prdct/',views.get_prdct),
    path('location/',views.location),
    path('fuel_location/',views.fuel_location),
    path('get_nearby_locations/',views.get_nearby_locations),
    path('buy_prdct/',views.buy_prdct),
    path('order_list/',views.order_list),
    path('get_usr_order/',views.get_usr_order),
    path('delivery_status/',views.delivery_status),
    path('ai_fuel_prediction/',views.ai_fuel_prediction,name='ai_fuel_prediction'),
    # path('dlvry_cmpltd/',views.dlvry_cmpltd)
]