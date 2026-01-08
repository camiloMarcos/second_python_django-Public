from django.shortcuts import render

# Create your views here.

def mechanic(request):
    return render(request, 'mechanic/index.html')
