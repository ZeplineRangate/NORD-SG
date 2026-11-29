from django import forms
from .models import Ammunition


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
