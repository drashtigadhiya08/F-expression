from django.shortcuts import render
from .models import Employee
from django.http import JsonResponse
from django.db.models import F
# Create your views here.

def f_api(request):
    amount = request.GET.get("amount")
    if not amount:
        return JsonResponse({
            "message":"please provide the amount of salary"
        })
    try:
        amount = int(amount)
    except ValueError:
        return JsonResponse({
            "error":"value error"
        })
    response = {}
    response["Before Update"] = list(  
        Employee.objects.values()
    )

    #dynamic salary increase
    Employee.objects.update(
        salary = F("salary")+amount
    )

    #after update
    response["after update"] = list(
        Employee.objects.values()
    )




    return JsonResponse(response,safe=False)