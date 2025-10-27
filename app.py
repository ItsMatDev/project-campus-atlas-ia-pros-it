import plotly.express as px
import pandas as pd
from collections import defaultdict


données = pd.read_csv('https://docs.google.com/spreadsheets/d/e/2PACX-1vSC4KusfFzvOsr8WJRgozzsCxrELW4G4PopUkiDbvrrV2lg0S19-zeryp02MC9WYSVBuzGCUtn8ucZW/pub?output=csv')

figure = px.pie(données, values='qte', names='region', title='quantité vendue par région')

agg = (
    données.assign(ca_ligne = données["prix"] * données["qte"])    
    .groupby("produit", as_index=False)   
      .agg(
          ca     = ("ca_ligne", "sum"),             
          volume = ("qte", "sum")                   
      )
)

ca_moyenne = agg["ca"].mean()
ca_mediane = agg["ca"].median()

volume_moyen   = agg["volume"].mean()
volume_mediane = agg["volume"].median()

volume_ecart_type = agg["volume"].std()     
volume_variance   = agg["volume"].var() 

print("\n— Statistiques globales (sur produits) —")
print(f"CA moyen par produit       : {ca_moyenne:.2f}")
print(f"CA médian par produit      : {ca_mediane:.2f}")
print(f"Volume moyen par produit   : {volume_moyen:.2f}")
print(f"Volume médian par produit  : {volume_mediane:.2f}")
print(f"Écart-type volume   : {volume_ecart_type:.2f}")
print(f"Variance volume     : {volume_variance:.2f}")

rows = données.to_dict(orient="records")

total = defaultdict(float)

for row in rows:
    produit = row.get("produit")
    quantite = row.get("qte")

    try:
        qte = float(str(quantite))
    except ValueError:
        continue

    if qte < 0:
        continue  
    total[produit] += qte

top_product  = max(total, key=total.get) 
flop_product = min(total, key=total.get)

print("Produit le plus vendu:", top_product)
print("Produit le moins vendu:", flop_product)

agg_qty = (
    données
    .groupby("produit", as_index=False)["qte"]
    .sum()
)

données["ca"] = données["prix"] * données["qte"]
agg_ca = (
    données
    .groupby("produit", as_index=False)["ca"]
    .sum()
)

figure_ventes = px.pie(agg_qty, values="qte", names="produit",
                        title="Répartition des ventes par produit")

figure_ca = px.pie(agg_ca, values="ca", names="produit",
                    title="Répartition du chiffre d'affaires par produit")

figure.write_html('ventes-par-region.html')
figure_ventes.write_html("ventes-par-produit.html")
figure_ca.write_html("ca-par-produit.html")

print('ventes-par-région.html généré avec succès !')
print('ventes-par-produit.html généré avec succès !')
print('ca-par-produit.html généré avec succès !')

