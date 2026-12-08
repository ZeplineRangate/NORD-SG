from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('', views.index, name='index'),

    path(
        'armor_list/',
        views.armor_list,
        name='armor-list'
    ),

    path(
        'ammo_list/',
         views.ammo_list,
        name='ammo-list'
    ),

    path(
        'armor/<int:pk>/delete/',
        views.delete_armor,
        name='delete-armor'
    ),

    path(
        'armor_detail/<int:pk>/',
        views.armor_detail,
        name='armor-detail'
    ),

    path(
        'ammo_list/compare/',
        views.compare_ammunition,
        name='ammunition-compare'
    ),

    path(
        'ammunition/<int:pk>/delete/',
        views.delete_ammunition,
        name='delete-ammunition'
    ),

    path(
        'ammunition/<int:pk>/',
        views.ammunition_detail,
        name='ammunition-detail'
    ),

    path(
        'weapon_list/',
         views.weapon_list,
         name='weapon-list'
    ),

    path(
        'weapons/<int:pk>/delete/',
        views.delete_weapon,
        name='delete-weapon'
    ),

    path(
        'weapons/<int:pk>/',
        views.weapon_detail,
        name='weapon-detail'
    ),

    path(
        'armor/<int:pk>/favorite/',
        views.toggle_armor_favorite,
        name='toggle-armor-favorite'
    ),

    path(
        'ammunition/<int:pk>/favorite/',
        views.toggle_ammunition_favorite,
        name='toggle-ammunition-favorite'
    ),

    path(
        'weapons/<int:pk>/favorite/',
        views.toggle_weapon_favorite,
        name='toggle-weapon-favorite'
    ),

    path(
        'login/',
        auth_views.LoginView.as_view(
            template_name='armor/login.html'
        ),
        name='login'
    ),

    path(
        'logout/',
        auth_views.LogoutView.as_view(),
        name='logout'
    ),

    path(
        'register/',
        views.register,
        name='register'
    ),

    path(
        'profile/',
        views.profile_view,
        name='profile'
    ),
]