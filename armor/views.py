from django.http import HttpResponse

def index(request):
    return HttpResponse('<h1>Norvinsk District Survival Guide - Armor Database</h1>')