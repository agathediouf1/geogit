from mon_application.models import Commune
from django.contrib.gis.utils import LayerMapping
from pathlib import Path

layer_mapping = {
    "nom":"NOM_COMM",
    "poly":"POLYGON",
}

Com_dept_Thies = Path(__file__).parent / 'data' / 'Com_dept_Thies' / 'Limites_communes_thies.shp'




    #charger les donnees des etablissements
def run():
    print('Chargement des communes...')
    LayerMapping(Commune, Com_dept_Thies, layer_mapping, transform=True).save(strict=False,)


