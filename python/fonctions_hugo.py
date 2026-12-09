import csv
from collections import defaultdict
from pathlib import Path
from statistics import mean, median

dossier_csv = Path(__file__).resolve().parent.parent / "csv"
fichier_propre = dossier_csv / "prix_extraits.csv"

def afficher_statistiques_prix():
    """Charge les prix extraits et affiche les analyses existantes."""
    prix_par_carburant = defaultdict(list)
    stations_par_carburant = defaultdict(list)
    prix_par_region = defaultdict(lambda: defaultdict(list))

    with open(fichier_propre, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f, delimiter=";")
        for row in reader:
            carburant = row["Carburant"]
            prix = float(row["Prix_EUR"])

            # 1. Statistiques globales par carburant
            prix_par_carburant[carburant].append(prix)

            # 2. Classement des stations (trié automatiquement par carburant)
            stations_par_carburant[carburant].append(
                (prix, row["Ville"], row["Adresse"], row["Département"])
            )

            # 3. Comparaison par région (séparée par type de carburant)
            prix_par_region[carburant][row["Région"]].append(prix)

    # --- EXEMPLES D'AFFICHAGE ---
    print("=== TOP 5 STATIONS E85 LES MOINS CHÈRES ===")
    for prix, ville, adresse, dept in sorted(stations_par_carburant["E85"])[:5]:
        print(f"{prix:.3f} € - {ville} ({dept}) : {adresse}")

    print("\n=== PRIX MOYEN SP98 PAR RÉGION ===")
    for region, valeurs in sorted(prix_par_region["SP98"].items(), key=lambda x: mean(x[1])):
        print(f"{region:<28} : {mean(valeurs):.3f} €")
