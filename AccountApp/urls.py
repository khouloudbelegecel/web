from django.urls import path
from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('home/<str:name>', home, name='homePageNoSlash'),
    # path('listSpecialties/', listSpecialties, name='listSpecialties'),
    path('listspecialties-view/', ListSpecialtiesView.as_view(), name='listSpecialtiesView'),
    path('detailSpecialty/<int:id>/', detailSpecialty, name='detailSpecialty'),
    path('addspecialty/', addSpecialtyView.as_view(), name='addSpecialtyView'),
]