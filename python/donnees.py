import csv
import json
from pathlib import Path

dossier_csv = Path(__file__).resolve().parent.parent / "csv"

fichier_entree = dossier_csv / "26_11_25_Carburant_france.csv"
fichier_sortie = dossier_csv / "prix_extraits.csv"
nom_colonne_json = "prix"  # À adapter selon le nom exact de votre colonne CSV

def extraire_prix():
    """Extrait les prix du CSV source vers prix_extraits.csv."""
    with open(fichier_entree, mode="r", encoding="utf-8-sig") as f_in, \
            open(fichier_sortie, mode="w", newline="", encoding="utf-8-sig") as f_out:
        # Adaptez delimiter=";" ou "," selon le séparateur de votre CSV actuel
        reader = csv.DictReader(f_in, delimiter=";")

        # On garde les colonnes d'origine + les nouvelles colonnes extraites
        colonnes_sortie = reader.fieldnames + ["Carburant", "Prix_EUR", "Mise_a_jour"]
        writer = csv.DictWriter(f_out, fieldnames=colonnes_sortie, delimiter=";")
        writer.writeheader()

        for ligne in reader:
            contenu_brut = ligne.get(nom_colonne_json, "").strip()
            if not contenu_brut:
                continue

            # Si la cellule ne possède pas les crochets [ ], on les ajoute
            if not contenu_brut.startswith("["):
                contenu_brut = f"[{contenu_brut}]"

            try:
                liste_carburants = json.loads(contenu_brut)
                for item in liste_carburants:
                    nouvelle_ligne = ligne.copy()
                    nouvelle_ligne["Carburant"] = item.get("@nom")
                    nouvelle_ligne["Prix_EUR"] = item.get("@valeur")
                    nouvelle_ligne["Mise_a_jour"] = item.get("@maj")
                    writer.writerow(nouvelle_ligne)
            except json.JSONDecodeError:
                # Ignore ou log les lignes où la cellule est vide ou mal formée
                continue

    print("Extraction terminée !")
