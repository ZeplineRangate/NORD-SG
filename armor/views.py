
from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST

from .models import Armor, Ammunition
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
    return render(request, 'armor/index.html', {
        'armors': armors,
        'ammunitions': ammunitions,
        'form': form
    })



@require_POST
def delete_ammunition(request, pk):
    ammo = get_object_or_404(Ammunition, pk=pk)
    ammo.delete()
    return redirect('index')
