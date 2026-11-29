from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('ammo_list/', views.ammo_list, name='ammo-list'),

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
        'ammunition/<int:pk>/,',
        views.ammunition_detail,
        name='ammunition-detail'
    ),

    path('weapon_list/', views.weapon_list, name='weapon-list'),

    path(
        'weapons/<int:pk>/',
        views.weapon_detail,
        name='weapon-detail'
    ),
]