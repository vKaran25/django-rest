from django.shortcuts import render
from django.http import JsonResponse
import json

def api_home(request,*args, **kwargs):
    body = request.body #bytestring of JSON data
    print(body)
    data = {}
    try:
        data = json.loads(body)
    except json.JSONDecodeError:
        data = {"error":"invalid json"}
    print(data)
    return JsonResponse({"message":"hello there it is your api response"})



