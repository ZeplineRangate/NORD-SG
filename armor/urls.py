from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path(
        'ammunition/<int:pk>/delete/',
        views.delete_ammunition,
        name='delete-ammunition'
    ),

    path(
        'weapons/<int:pk>/',
        views.weapon_detail,
        name='weapon-detail'
    ),
]