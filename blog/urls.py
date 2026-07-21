from django.urls import path
from . import views

urlpatterns =[
    path('f/',views.f_api,name='f_api'),
]