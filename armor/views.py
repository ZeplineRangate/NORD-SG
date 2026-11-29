
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from unicodedata import category

from .models import Armor, Ammunition, Weapon
from .forms import AmmunitionForm


def index(request):
    if request.method == 'POST':
        form = AmmunitionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('index')
    else:
        form = AmmunitionForm()

    armors = Armor.objects.all()
    ammunitions = Ammunition.objects.all()

    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    weapons = Weapon.objects.all()
    if query:
        weapons = weapons.filter(name__icontains=query)
    if category:
        weapons = weapons.filter(category=category)

    return render(request, 'armor/index.html', {
        'armors': armors,
        'ammunitions': ammunitions,
        'weapons': weapons,
        'query': query,
        'category': category,
        'form': form
    })


@require_POST
def delete_ammunition(request, pk):
    ammo = get_object_or_404(Ammunition, pk=pk)
    ammo.delete()
    return redirect('index')


def weapon_detail(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)

    return render(request, 'armor/weapon_detail.html', {
        'weapon': weapon
    })

