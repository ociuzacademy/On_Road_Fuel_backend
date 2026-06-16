from django.contrib import admin
from django.urls import path
from.import views

urlpatterns = [

    path('admin/',views.admin,name="admin"),
    path('add_price/',views.add_price,name="add_price"),
    path('price_table/',views.price_table,name="price_table"),
    path('edit_prdct/<int:id>/',views.edit_prdct,name="edit_prdct"),
    path('delete/<int:id>/', views.delete, name="delete"),
    path('view_user/',views.view_user,name="view_user"),
    path('view_fuel_station/',views.view_fuel_station,name="view_fuel_station"),
    path('login/',views.login,name="login"),
    path('logout/',views.logout,name="logout"),
  

  

]