from django.test import SimpleTestCase

from .resta import resta


class RestaTests(SimpleTestCase):
    def test_resta_positivos(self):
        self.assertEqual(resta(5, 3), 2)

    def test_resta_negativo(self):
        self.assertEqual(resta(2, 5), -3)
