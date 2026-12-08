from django.db import models
from django.conf import settings

class UserProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    nickname = models.CharField(
        max_length=50,
        blank=True
    )

    def __str__(self):
        return self.user.username

class Armor(models.Model):
    name = models.CharField(max_length=255)
    category = models.CharField(max_length=255, default = "BA")
    armor_class = models.IntegerField(default=1)
    durability = models.IntegerField(default=100)
    plate = models.BooleanField(default = False)
    side_plate = models.BooleanField(default = False)
    protection_area = models.CharField(max_length=255, default = "Thorax, Back, Stomach")
    description = models.TextField(default = "")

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
    ergonomics = models.FloatField(default=0)
    vertical_recoil = models.IntegerField(default=0)
    horizontal_recoil = models.IntegerField(default=0)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name

class ArmorFavorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="armor_favorites"
    )

    armor = models.ForeignKey(
        Armor,
        on_delete=models.CASCADE,
        related_name="favorites"
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "armor"],
                name="unique_user_armor_favorite"
            )
        ]

    def __str__(self):
        return f"{self.user} - {self.armor}"


class AmmunitionFavorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="ammunition_favorites"
    )

    ammunition = models.ForeignKey(
        Ammunition,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "ammunition"],
                name="unique_user_ammunition_favorite"
            )
        ]


class WeaponFavorite(models.Model):
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="weapon_favorites"
    )

    weapon = models.ForeignKey(
        Weapon,
        on_delete=models.CASCADE
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["user", "weapon"],
                name="unique_user_weapon_favorite"
            )
        ]