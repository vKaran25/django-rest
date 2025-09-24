from django.contrib import admin
from django.urls import path
from . import views

#request -> httprequest -> django 
urlpatterns = [
    path('',views.api_home)

]
