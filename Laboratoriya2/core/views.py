from django.shortcuts import render
from django.http import HttpResponse
def home(request):
    return HttpResponse("Ana səhifəyə xoş gəlmisiniz!")
def about(request):
    return HttpResponse("Haqqımızda səhifəsi")


def contact(request):
    return HttpResponse("Əlaqə səhifəsi")

# Create your views here.
