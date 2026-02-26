import unittest
from main import es_par

class TestEsPar(unittest.TestCase):
    def test_numeros_pares(self):
        self.assertTrue(es_par(2))
        self.assertTrue(es_par(100))
        self.assertTrue(es_par(0))

    def test_numeros_impares(self):
        self.assertFalse(es_par(3))
        self.assertFalse(es_par(71))

if __name__ == '__main__':
    unittest.main()
