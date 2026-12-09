# SAE 1.05 - Programmation
**Analyse de la répartition des stations services en France et de leurs caractéristiques types** 
## Objectif 
Notre objectif est de classer les stations essences en fonctions de différents critères tel que les prix proposés, leur position ou encore leur disponibilité (heure d'ouverture et si service 24h/7j)

A terme, l'idée est de rendre un projet permettant nottament de trouver les stations les plus intéressantes entre le prix des carburants, leurs services ou encore leur proximité de grands axes routiers.

## Les données
### Récupération des données
Les données proviennent du site officiel de l'état : [www.data.gouv.fr](https://www.data.gouv.fr/datasets/prix-des-carburants-en-france-flux-instantane-v2-amelioree?resource_id=edd67f5b-46d0-4663-9de9-e5db1c880160&)

Les données collectées sont : 
- La localisation des stations essences en France
- Les carburants proposé dans les stations
- Le prix des carburants
- Les horaires d'ouvertures
- Les services proposés

### Traitement des données
L'objectif va être de traiter les données de façon à ce que l'on puisse comparé les meilleurs stations en France mais encore les départements / régions où les carburants sont les moins chère.

- Station avec le carburant le moins chère dans un certain rayon
- Station la plus intéressante pour l'usager

## Cahier des charges
### Fonctionnalitées
| Tâches | Membre | Date de début de la tâche |
|-|-|-|
| Récupération des carburants | Hugo |
| Récupération du prix des carburants | Hugo |
| Statistique des prix | Hugo |
| Classement des stations | Hugo |
| Classification tarifaire | Hugo |
| Comparaison par département | Hugo |
| Comparaison par régions | Hugo |
| Fiabilité des prix | Hugo |
| ------------------ | ---- | -------- |
| Calcul des distances GPS | Enzo |
| Recherche par proximité | Enzo |
| Recherche par rayon | Enzo |
| Analyse des horaires | Enzo |
| Automates 24h/24 | Enzo |
| Ruptures de carburant | Enzo |
| Analyse des services | Enzo |

### Fonctionnalitées secondaire (bonus)
| Tâches | Membre | Date de début de la tâche |
|-|-|-|
| Placement de la station sur une carte | Hugo |
| Affichage des carburants | Hugo |
| Affichage du prix des carburants | Hugo |
| ------------------ | ---- | -------- |
| Création de l'interface graphique | Enzo |