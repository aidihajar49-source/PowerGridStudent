
import unittest
import xmlrunner

from Terrain import Terrain, Case

class TestTerrain(unittest.TestCase):
    def test_chargement(self):

      terrain1 = Terrain()
      terrain1.charger("terrains/t1.txt")
      self.assertEqual(terrain1.hauteur, 10)
      self.assertEqual(terrain1.largeur, 21)
      self.assertEqual(terrain1.get_entree(), (9, 17))
      clients_t1 = [
        (2, 10),
        (4, 17),
        (7, 6)
       ]
      self.assertEqual(terrain1.get_clients(), clients_t1)

      terrain2 = Terrain()
      terrain2.charger("terrains/t2.txt")
      self.assertEqual(terrain2.hauteur, 10)
      self.assertEqual(terrain2.largeur, 21)
      self.assertEqual(terrain2.get_entree(), (5, 4))
      clients_t2 = [
        (1, 3),
        (1, 20),
        (3, 9),
        (6, 19),
        (8, 7),
        (8, 19),
        (9, 3)
      ]
      self.assertEqual(terrain2.get_clients(), clients_t2)


    def test_get_entree(self):
        t = Terrain()
        t.cases = [
                [Case.VIDE, Case.VIDE, Case.ENTREE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        entree = t.get_entree()
        self.assertIsNotNone(entree)
        self.assertEqual(entree[0], 0)
        self.assertEqual(entree[1], 2)

    def test_accesseur(self):
        t = Terrain()
        t.cases = [
                [Case.ENTREE, Case.VIDE, Case.VIDE],
                [Case.CLIENT, Case.CLIENT, Case.CLIENT],
        ]
        self.assertEqual(t[0][0], Case.ENTREE)
        self.assertEqual(t[0][1], Case.VIDE)
        self.assertEqual(t[1][2], Case.CLIENT)

if __name__ == "__main__":
    unittest.main(testRunner=xmlrunner.XMLTestRunner(output="test-reports"))

