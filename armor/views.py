
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from unicodedata import category

from .models import Armor, Ammunition, Weapon
from .forms import AmmunitionForm


def index(request):

    armors = Armor.objects.all()

    return render(request, 'armor/index.html', {
        'armors': armors,
    })


@require_POST
def delete_ammunition(request, pk):
    ammo = get_object_or_404(Ammunition, pk=pk)
    ammo.delete()
    return redirect('ammo-list')

def ammo_list(request):
    if request.method == 'POST':
        form = AmmunitionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('ammo-list')
    else:
        form = AmmunitionForm()

    ammunitions = Ammunition.objects.all()

    return render(request, 'armor/ammo_list.html', {
        'ammunitions': ammunitions,
        'form': form
    })

def compare_ammunition(request):
    ammo1_id = request.GET.get('ammo1')
    ammo2_id = request.GET.get('ammo2')

    if not ammo1_id or not ammo2_id:
        return redirect('ammo-list')

    ammo1 = get_object_or_404(Ammunition, pk=ammo1_id)
    ammo2 = get_object_or_404(Ammunition, pk=ammo2_id)

    return render(request, 'armor/ammunition_compare.html', {
        'ammo1': ammo1,
        'ammo2': ammo2
    })

def weapon_list(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()

    weapons = Weapon.objects.all()

    if query:
        weapons = weapons.filter(name__icontains=query)

    if category:
        weapons = weapons.filter(category=category)

    return render(request, 'armor/weapon_list.html', {
        'weapons': weapons,
        'query': query,
        'category': category
    })


def weapon_detail(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)

    return render(request, 'armor/weapon_detail.html', {
        'weapon': weapon
    })

def ammunition_detail(request, pk):
    ammunition = get_object_or_404(Ammunition, pk=pk)

    return render(request, 'armor/ammunition_detail.html', {
        'ammunition': ammunition
    })