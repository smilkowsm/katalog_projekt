from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),

    path('gry/', views.gry, name='gry'),
    path('filmy/', views.filmy, name='filmy'),
    path('ksiazki/', views.ksiazki, name='ksiazki'),

    path('dodaj-gre/', views.dodaj_gre, name='dodaj_gre'),
    path('dodaj-film/', views.dodaj_film, name='dodaj_film'),
    path('dodaj-ksiazke/', views.dodaj_ksiazke, name='dodaj_ksiazke'),

    path('usun-gre/<int:pk>/', views.usun_gre, name='usun_gre'),
    path('usun-film/<int:pk>/', views.usun_film, name='usun_film'),
    path('usun-ksiazke/<int:pk>/', views.usun_ksiazke, name='usun_ksiazke'),

    path('ocen-gre/<int:pk>/', views.ocen_gre, name='ocen_gre'),
    path('ocen-film/<int:pk>/', views.ocen_film, name='ocen_film'),
    path('ocen-ksiazke/<int:pk>/', views.ocen_ksiazke, name='ocen_ksiazke'),
    
    path('newsy/', views.newsy, name='newsy'),
]