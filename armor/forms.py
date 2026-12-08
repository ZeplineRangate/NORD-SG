from django import forms
from .models import Ammunition, Armor, Weapon, UserProfile

class ArmorForm(forms.ModelForm):
    class Meta:
        model = Armor
        fields = [
            'name',
            'category',
            'armor_class',
            'durability',
            'plate',
            'side_plate',
            'protection_area',
            'description',
        ]

class AmmunitionForm(forms.ModelForm):
    class Meta:
        model = Ammunition
        fields = [
            'name',
            'caliber',
            'penetration',
            'damage',
            'armorDamage',
            'muzzleV',
            'description'
        ]

class WeaponForm(forms.ModelForm):
    class Meta:
        model = Weapon
        fields = [
            'name',
            'category',
            'caliber',
            'fire_rate',
            'ergonomics',
            'vertical_recoil',
            'horizontal_recoil',
            'description',
        ]

class UserProfileForm(forms.ModelForm):
    class Meta:
        model = UserProfile
        fields = ["nickname"]