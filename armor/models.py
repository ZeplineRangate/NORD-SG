from django.db import models


class Armor(models.Model):
    name = models.CharField(max_length=255)
    armor_class = models.IntegerField(default=1)
    durability = models.IntegerField(default=100)

    def __str__(self):
        return self.name


class Ammunition(models.Model):
    name = models.CharField(max_length=255)
    caliber = models.CharField(max_length=50)
    penetration = models.IntegerField(default=0)
    damage = models.IntegerField(default=0)
    armorDamage = models.FloatField(default=0)
    muzzleV = models.IntegerField(default=0)
    description = models.TextField(blank=True)


    def __str__(self):
        return self.name

class Weapon(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=255, default = "Unknown")
    caliber = models.CharField(max_length=50)
    fire_rate = models.IntegerField(default=0)
    ergonomics = models.IntegerField(default=0)
    vertical_recoil = models.IntegerField(default=0)
    horizontal_recoil = models.IntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name