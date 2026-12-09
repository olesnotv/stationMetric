import math

def calcul_distance_gps(latitude1, longitude1, latitude2, longitude2):
    """
    Calcule la distance à vol d'oiseau entre deux points GPS
    à l'aide de la formule de Haversine.

    Paramètres :
        latitude1 : latitude du premier point en degrés décimaux
        longitude1 : longitude du premier point en degrés décimaux
        latitude2 : latitude du deuxième point en degrés décimaux
        longitude2 : longitude du deuxième point en degrés décimaux

    Retour :
        Distance entre les deux points en kilomètres (float).
    """

    # Rayon moyen de la Terre en kilomètres.
    rayon_terre = 6371

    # Conversion des degrés en radians
    latitude1 = math.radians(latitude1)
    longitude1 = math.radians(longitude1)
    latitude2 = math.radians(latitude2)
    longitude2 = math.radians(longitude2)
    # Calcul des différences de latitude et de longitude.
    difference_latitude = latitude2 - latitude1
    difference_longitude = longitude2 - longitude1
    # Application de la formule de Haversine.
    a = math.sin(difference_latitude / 2) ** 2
    a = a + math.cos(latitude1) * math.cos(latitude2) * math.sin(difference_longitude / 2) ** 2

    # Limitation de a à 1 pour éviter une éventuelle erreur de décimal
    if a > 1:
        a = 1

    distance = 2 * rayon_terre * math.asin(math.sqrt(a))

    return round(distance, 2)

def recherche_stations_proches(stations, latitude, longitude, rayon):
    """
    Recherche les stations-service situées dans un rayon donné
    autour d'une position GPS.

    Paramètres :
        stations : liste des dictionnaires des stations-service
        latitude : latitude de l'utilisateur
        longitude : longitude de l'utilisateur
        rayon : distance maximale en kilomètres

    Retour :
        Liste des stations situées dans le rayon demandé,
        avec leur distance en kilomètres.
    """

    stations_proches = []
    for station in stations:
        # Récupération des coordonnées GPS de la station.
        latitude_station = station["latitude"]
        longitude_station = station["longitude"]

        # Calcul de la distance entre l'utilisateur et la station.
        distance = calcul_distance_gps(
            latitude,
            longitude,
            latitude_station,
            longitude_station
        )

        # Vérification que la station se trouve dans le rayon.
        if distance <= rayon:
            station_proche = station.copy()
            station_proche["distance"] = distance
            stations_proches.append(station_proche)

    return stations_proches


if __name__ == "__main__":
    stations_test = [
        {
            "id": 1,
            "latitude": 46.1603,
            "longitude": -1.1511
        },
        {
            "id": 2,
            "latitude": 46.1700,
            "longitude": -1.1400
        },
        {
            "id": 3,
            "latitude": 48.8566,
            "longitude": -1.3522
        }
    ]

    # Position GPS de l'utilisateur.
    latitude = 46.1603
    longitude = -1.1511

    # Rayon de recherche en kilomètres.
    rayon = 1000

    # Recherche des stations à proximité.
    resultat = recherche_stations_proches(
        stations_test, latitude, longitude, rayon
    )

    # Affichage des résultats.
    for station in resultat:
        print("Station", station["id"], ":", station["distance"], "km")
