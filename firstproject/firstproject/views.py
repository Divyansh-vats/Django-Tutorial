from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return HttpResponse("Hello, this is my Blog Home Page! Hello Divyansh Vats")
    return render(request,'index.html')
def about(request):
    return HttpResponse("Hello, this is my Blog About Page! Hello Divyansh Vats")
def contact(request):
    return HttpResponse("Hello, this is my Blog Contact Page! Hello Divyansh Vats")
def personal(request):
    return HttpResponse("Hello, this is my Blog Personal Page! Hello Divyansh Vats")


