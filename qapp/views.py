from django.shortcuts import render
from django.http import JsonResponse
from .models import Employee
from django.db.models import Q
# Create your views here.

def q_api(request):
    name = request.GET.get('name')
    city = request.GET.get('city')
    age = request.GET.get('age')

    query = Q()

    if name:
        query &= Q(name__icontains=name)


    return JsonResponse({
        "message":"hello"
    })