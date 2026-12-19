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








'''def map_view(request):
     Limites des communes en GeoJSON
     communes = Commune.objects.exclude(poly__isnull=True).annotate(nb=Count("etablissements"))
     communes_geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "geometry": json.loads(c.poly.geojson),
                "properties": {"nom": c.nom, "nb": c.nb},
            }
            for c in communes
        ],
    }

    # Établissements en GeoJSON
    etabs = Etablissement.objects.exclude(geom__isnull=True).select_related("categorie", "commune")
    etabs_geojson = {
        "type": "FeatureCollection",
        "features": [
            {
                "type": "Feature",
                "geometry": json.loads(e.geom.geojson),
                "properties": {
                    "id": e.id,
                    "nom": e.nom,
                    "categorie": e.categorie.nom,
                    "commune": e.commune.nom if e.commune else "—",
                },
            }
            for e in etabs
        ],
    }

    return render(request, "map.html", {
        "communes": communes_geojson,
        "etablissements": etabs_geojson,
    })'''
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
def carte(request):
    return render(request, 'carte.html')