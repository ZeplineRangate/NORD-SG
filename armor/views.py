from django.shortcuts import render, get_object_or_404, redirect
from django.views.decorators.http import require_POST
from django.contrib.auth.forms import UserCreationForm
from django.core.exceptions import PermissionDenied
from .models import Armor, Ammunition, Weapon, ArmorFavorite, AmmunitionFavorite, WeaponFavorite, UserProfile
from .forms import ArmorForm, AmmunitionForm, WeaponForm, UserProfileForm
from django.contrib.auth.decorators import login_required
from django.db.models import Q

def index(request):

    armors = Armor.objects.all()

    return render(request, 'armor/index.html', {
        'armors': armors,
    })

def armor_list(request):
    if request.method == 'POST':
        if not request.user.has_perm('armor.add_armor'):
            raise PermissionDenied

        form = ArmorForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('armor-list')
    else:
        form = ArmorForm()

    armors = Armor.objects.all()

    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')

    if query:
        armors = armors.filter(name__icontains=query)

    if category:
        armors = armors.filter(category=category)

    return render(request, 'armor/armor_list.html', {
        'armors': armors,
        'form': form,
        'query': query,
        'selected_category': category,
    })

def armor_detail(request, pk):
    armor = get_object_or_404(Armor, pk=pk)

    is_favorited = False

    if request.user.is_authenticated:
        is_favorited = ArmorFavorite.objects.filter(
            user=request.user,
            armor=armor
        ).exists()

    return render(request, 'armor/armor_detail.html', {
        'armor': armor,
        'is_favorited': is_favorited,
    })

@login_required(login_url='login')
@require_POST
def toggle_armor_favorite(request, pk):
    armor = get_object_or_404(Armor, pk=pk)

    favorite, created = ArmorFavorite.objects.get_or_create(
        user=request.user,
        armor=armor
    )

    if not created:
        favorite.delete()

    return redirect('armor-detail', pk=pk)

@require_POST
def delete_armor(request, pk):
    if not request.user.has_perm('armor.delete_armor'):
        raise PermissionDenied

    armor = get_object_or_404(Armor, pk=pk)
    armor.delete()
    return redirect('armor-list')

@require_POST
def delete_ammunition(request, pk):
    if not request.user.has_perm('armor.delete_ammunition'):
        raise PermissionDenied

    ammo = get_object_or_404(Ammunition, pk=pk)
    ammo.delete()
    return redirect('ammo-list')

def ammo_list(request):
    if request.method == 'POST':
        if not request.user.has_perm('armor.add_ammunition'):
            raise PermissionDenied

        form = AmmunitionForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('ammo-list')
    else:
        form = AmmunitionForm()

    query = request.GET.get('q', '').strip()

    ammunitions = Ammunition.objects.all()

    if query:
        ammunitions = ammunitions.filter(
            Q(name__icontains=query) |
            Q(caliber__icontains=query)
        )

    return render(request, 'armor/ammo_list.html', {
        'ammunitions': ammunitions,
        'form': form,
        'query': query,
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
@login_required(login_url='login')
@require_POST
def toggle_ammunition_favorite(request, pk):
    ammunition = get_object_or_404(Ammunition, pk=pk)

    favorite, created = AmmunitionFavorite.objects.get_or_create(
        user=request.user,
        ammunition=ammunition
    )

    if not created:
        favorite.delete()

    return redirect('ammunition-detail', pk=pk)


def weapon_list(request):
    query = request.GET.get('q', '').strip()
    category = request.GET.get('category', '')

    weapons = Weapon.objects.all()

    if query:
        weapons = weapons.filter(name__icontains=query)

    if category:
        weapons = weapons.filter(category=category)

    # Handle weapon creation
    if request.method == 'POST':
        if not request.user.has_perm('armor.add_weapon'):
            raise PermissionDenied

        form = WeaponForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('weapon-list')
    else:
        form = WeaponForm()

    return render(request, 'armor/weapon_list.html', {
        'weapons': weapons,
        'query': query,
        'category': category,
        'form': form,
    })

def weapon_detail(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)

    is_favorited = False

    if request.user.is_authenticated:
        is_favorited = WeaponFavorite.objects.filter(
            user=request.user,
            weapon=weapon
        ).exists()

    return render(request, 'armor/weapon_detail.html', {
        'weapon': weapon,
        'is_favorited': is_favorited,
    })

@require_POST
def delete_weapon(request, pk):
    if not request.user.has_perm('armor.delete_weapon'):
        raise PermissionDenied

    weapon = get_object_or_404(Weapon, pk=pk)
    weapon.delete()

    return redirect('weapon-list')


@login_required(login_url='login')
@require_POST
def toggle_weapon_favorite(request, pk):
    weapon = get_object_or_404(Weapon, pk=pk)

    favorite, created = WeaponFavorite.objects.get_or_create(
        user=request.user,
        weapon=weapon
    )

    if not created:
        favorite.delete()

    return redirect('weapon-detail', pk=pk)


def ammunition_detail(request, pk):
    ammunition = get_object_or_404(Ammunition, pk=pk)

    is_favorited = False

    if request.user.is_authenticated:
        is_favorited = AmmunitionFavorite.objects.filter(
            user=request.user,
            ammunition=ammunition
        ).exists()

    return render(request, 'armor/ammunition_detail.html', {
        'ammunition': ammunition,
        'is_favorited': is_favorited,
    })

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()

    return render(request, 'armor/register.html', {
        'form': form,
    })

@login_required(login_url='login')
def profile_view(request):
    user = request.user

    profile, created = UserProfile.objects.get_or_create(
        user=user
    )

    if request.method == "POST":
        form = UserProfileForm(request.POST, instance=profile)

        if form.is_valid():
            form.save()
            return redirect('profile')
    else:
        form = UserProfileForm(instance=profile)

    if user.is_superuser:
        role = "Administrator"
    elif user.groups.filter(name="Creator").exists():
        role = "Creator"
    else:
        role = "Ordinary User"

    armor_favorites = ArmorFavorite.objects.filter(
        user=user
    ).select_related("armor")

    ammunition_favorites = AmmunitionFavorite.objects.filter(
        user=user
    ).select_related("ammunition")

    weapon_favorites = WeaponFavorite.objects.filter(
        user=user
    ).select_related("weapon")

    return render(request, 'armor/profile.html', {
        'profile': profile,
        'form': form,
        'role': role,
        'armor_favorites': armor_favorites,
        'ammunition_favorites': ammunition_favorites,
        'weapon_favorites': weapon_favorites,
    })