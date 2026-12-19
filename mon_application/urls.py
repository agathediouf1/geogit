"""
URL configuration for mon_project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""



from django.contrib import admin
from django.urls import path

from mon_application import views

urlpatterns = [
   path('', views.home, name='home'),
   path('etablissements/', views.etablissements_List, name='etablissement_list'),
   path('detail_etablissement/<int:id>/', views.detail_etablissement, name="detail_etablissement"),
   path('creer_etablissement/', views.creer_etablissement, name='creer_etablissement'),
   path('carte/', views.carte, name='carte'),
   path('etablissements_geojson',views.geojson_data,name='etablissements_geojson'),
   
   path('communes_geojson', views.communes_geojson, name='communes_geojson'),
]