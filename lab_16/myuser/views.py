from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.
def Login (request):
    return HttpResponse('<h1> hello this is login </h1>')
def Register (request):
    return HttpResponse('<h1> hello this is register </h1>')
def Logout (request):
    return HttpResponse('<h1> hello this is Logout </h1>')