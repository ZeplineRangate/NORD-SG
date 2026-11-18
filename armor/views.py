from django.shortcuts import render
from .models import Armor


def index(request):
    records = Armor.objects.all()
    return render(request, 'armor/index.html', {'records': records})