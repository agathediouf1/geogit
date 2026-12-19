
const legend = L.control({ position: 'bottomright' });

legend.onAdd = function (map) {

    const div = L.DomUtil.create('div', 'info legend');

    const couleurs = {
        "Hôpital": "#e92525",
        "Centre de santé": "#247bcc",
        "Poste de santé": "#1cdd46",
        "Centre médico social": "#9E9E9E"
    };

    div.innerHTML = "<h4>Établissements sanitaires</h4>";

    for (const categorie in couleurs) {

        div.innerHTML += `
            <div style={background:"white"}>
                <span style="
                    display:inline-block;
                    width:12px;
                    height:12px;
                    border-radius:50%;
                    background:${couleurs[categorie]};
                    margin-right:8px;
                "></span>
                ${categorie}
            </div>
        `;
    }

    return div;
};


////////////////////////////////////////////////////
// Helper functions
const getColorByType = (type) => {
    const colors = {
        'Hôpital privé': '#e92525',
        'Hôpital public': '#e92525',
        'Centre de santé': '#247bcc',
        'Poste de santé': '#1cdd46',
        'Centre médico social': '#9E9E9E'
    };
    return colors[type] || '#2b4d63';
};

const styleFunction = (feature) => {
    return {
        fillColor: getColorByType(feature.properties.categorie_nom),
        weight: 2,
        opacity: 1,
        color: 'black',
        dashArray: '3',
        fillOpacity: 0.9
    };
};

// Style des limites communales
const styleCommune = {
    color: '#333',
    weight: 2,
    fillColor: '#3388ff',
    fillOpacity: 0.08
};


window.addEventListener('map:init', function(e) {
    const map = e.detail.map;
    const lc = map.layerscontrol;

    // ---------- Limites des communes ----------
    fetch("/communes_geojson")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP");
      return response.json();
    })
    .then(data => {
      const communes = L.geoJSON(data, {
                style: styleCommune,
                onEachFeature: function (feature, layer) {
                    const nom = feature.properties.nom;
                    const nb = feature.properties.nb;
                    layer.bindTooltip(nom, { sticky: true });
                    layer.bindPopup(`<b>${nom}</b><br>${nb} établissement(s)`);
                }
      });
        communes.addTo(map);
        communes.bringToBack();   // les communes restent sous les établissements
        lc.addOverlay(communes, 'Communes');
    })


    // ---------- Établissements ----------
    fetch("/etablissements_geojson")
    .then(response => {
      if (!response.ok) throw new Error("Erreur HTTP");
      return response.json();
    })
    .then(data => {
      const etaBlissement = L.geoJSON(data,{
                pointToLayer(feature, latlng) {
                    return L.circleMarker(latlng, styleFunction(feature));
                    },
                onEachFeature: function (feature, layer) {
                    const nom = feature.properties.nom;
                    const categorie = feature.properties.categorie_nom;
                    layer.bindPopup(`<b>${nom}</b><br>${categorie}`);
                }
    });
        etaBlissement.addTo(map)
        lc.addOverlay(etaBlissement, 'Établissements');
        map.fitBounds(etaBlissement.getBounds()); 
        legend.addTo(map);

        })

        
                
    })