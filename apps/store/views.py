from django.shortcuts import render

def library(request):
    return render(request, 'index.html', context={'first_name': 'Sasha'})
