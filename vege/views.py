from django.shortcuts import render
from django.http import HttpResponse

def receipes(request):
    print("receipe")
    return render(request, 'receipe.html')
