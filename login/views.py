from django.shortcuts import render
from django.http import HttpResponse

# # Create your views here.
# def  inicio(request):
#     return render(request, 'login/inicio.html')

def inicio(request):
    return HttpResponse("¡Hola desde otra vista!")