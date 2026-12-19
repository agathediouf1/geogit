from django.http import JsonResponse
from django.shortcuts import render
from .models import Etablissement
from .forms import EtablissementModelForm
from django.shortcuts import redirect
import json
from django.db.models import Count
from .models import Commune, Etablissement


# Create your views here.

def etablissements_List(request):
    etablissements = Etablissement.objects.all()
    return render(request, 'etablissement_list.html', {'etablissements': etablissements})

def carte(request):
    return render(request, 'carte.html')


def detail_etablissement(request, id):
    etablissement = Etablissement.objects.get(id=id)
    context={
        'etablissement': etablissement
    }
    return render(request, 'detail_etablissement.html', context)
def home (request):
    return render(request,'home.html')

def  creer_etablissement(request):
    if request.method == 'POST' :
        form = EtablissementForm(request.POST)
        if form.Is_valid() :
            nom = form.cleaned_data[ 'nom' ]
            categorie = form.cleaned_data[ 'categorie' ]
            etablissement = Etablissement(nom = nom, categorie = categorie)
            etablissement.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementForm()
    return render(request, 'creer_etablissement.html', {'form': form})
def  creer_etablissement(request):
    if request.method == 'POST' :
        form = EtablissementModelForm(request.POST)
        if form.Is_valid() :
            
            etablissement = form.save()
            return redirect('etablissement_list')
    else:
        form = EtablissementModelForm()
    return render(request, 'creer_etablissement.html', {'form': form})




def geojson_data(resquest):
    geojson={
        "type": "FeatureCollection",
        "features": []
    }
    etablissements = Etablissement.objects.select_related('categorie').all()

    for eta  in etablissements:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
               
                "nom": eta.nom,
                "categorie_nom": eta.categorie.nom,
            },
            "geometry": {
                "type": "Point",
                "coordinates": [eta.geom.x, eta.geom.y] 
            }
            })
    return JsonResponse(geojson,json_dumps_params={
    'ensure_ascii': False
    })


def communes_geojson(request):
    geojson = {
        "type": "FeatureCollection",
        "features": []
    }
    communes = Commune.objects.exclude(poly__isnull=True).annotate(nb=Count('etablissements'))

    for commune in communes:
        geojson['features'].append({
            "type": "Feature",
            "properties": {
                "nom": commune.nom,
                "nb": commune.nb,
            },
            "geometry": {
                "type": "Polygon",
                "coordinates": commune.poly.coords
            }
        })
    return JsonResponse(geojson, json_dumps_params={
        'ensure_ascii': False
    })
