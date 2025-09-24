from django.shortcuts import render
from django.http import JsonResponse,HttpResponse
import json
from products.models import Product
from django.forms.models import model_to_dict      #does exactly what it says

def api_home(request,*args, **kwargs):
    # body = request.body #bytestring of JSON data
    # print(body)
    # data = {}
    # try:
    #     data = json.loads(body)
    # except json.JSONDecodeError:
    #     data = {"error":"invalid json"}
    # print(data)
    # data['headers'] = request.headers
    # data['content_type'] = request.content_type
    # return JsonResponse({"message":"hello there it is your api response"})
    model_data = Product.objects.all().order_by("?").first() #basically gets the random data from db
    data={}
    if model_data:
        # data['id'] = model_data.id                #id is by default present in a model
        # data['title'] = model_data.title
        # data['content'] = model_data.content
        # data['price'] = model_data.price              we can put model to dict method instead of all this
        #models  instance(model_data) -> turn into a python dict -> return json to client
        data = model_to_dict(model_data,fields=['title','price'])           #fields will response with exact fields
    return JsonResponse(data)   #now when we run basic.py we will echo back the random data
    # return HttpResponse(data,headers={'content_type':'application/json'})      #http response accept str but we sending it dict  (it is basically a hard way to do above where we are not using django rest and it will give errors in decimal coz decimal will not be converted to json properly)