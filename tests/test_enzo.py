import unittest
import sys
from pathlib import Path

# Permet d'importer les modules du dossier python depuis les tests.
sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "python"))
from fonctions_enzo import calcul_distance_gps, recherche_stations_proches


class TestEnzo(unittest.TestCase):
    def test_distance_nulle(self):
        self.assertEqual(calcul_distance_gps(46.16, -1.15, 46.16, -1.15), 0.0)

    def test_distance_un_degre(self):
        self.assertAlmostEqual(calcul_distance_gps(0, 0, 0, 1), 111.19, places=2)

    def test_recherche_rayon(self):
        stations = [{"id": 1, "latitude": 0, "longitude": 0},
                    {"id": 2, "latitude": 0, "longitude": 1}]
        resultat = recherche_stations_proches(stations, 0, 0, 10)
        self.assertEqual(len(resultat), 1)
        self.assertEqual(resultat[0]["id"], 1)
        self.assertNotIn("distance", stations[0])
