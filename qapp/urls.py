from django.urls import path
from . import views

urlpatterns = [
    path('q/',views.q_api, name="q_api"),
]