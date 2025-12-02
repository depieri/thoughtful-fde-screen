# tests/test_package_sorter.py

import unittest

# Importa a função sort do módulo package_sorter.
# Conteúdo de retorno do import: referência à função sort.
from src.package_sorter import sort


class TestPackageSorter(unittest.TestCase):
    """
    Testes unitários para a função sort.
    Cada teste verifica uma combinação específica das regras
    de volume, dimensões e massa.
    """

    def test_standard_when_not_bulky_and_not_heavy(self):
        # Pacote pequeno e leve.
        # Esperado: "STANDARD".
        result = sort(width=10, height=20, length=30, mass=5)
        # Conteúdo de result: string "STANDARD".
        self.assertEqual(result, "STANDARD")

    def test_bulky_by_volume_only(self):
        # Volume = 100 * 100 * 100 = 1_000_000 cm³ (limite exato).
        # Não é pesado (mass < 20).
        # Esperado: "SPECIAL".
        result = sort(width=100, height=100, length=100, mass=10)
        # Conteúdo de result: string "SPECIAL".
        self.assertEqual(result, "SPECIAL")

    def test_bulky_by_dimension_only(self):
        # Uma dimensão >= 150 cm (limite exato).
        # Volume menor que 1_000_000 cm³, massa leve.
        # Esperado: "SPECIAL".
        result = sort(width=150, height=10, length=10, mass=5)
        # Conteúdo de result: string "SPECIAL".
        self.assertEqual(result, "SPECIAL")

    def test_heavy_only(self):
        # Massa = 20 kg (limite exato), dimensões pequenas.
        # Não é volumoso, mas é pesado.
        # Esperado: "SPECIAL".
        result = sort(width=10, height=10, length=10, mass=20)
        # Conteúdo de result: string "SPECIAL".
        self.assertEqual(result, "SPECIAL")

    def test_rejected_when_bulky_and_heavy(self):
        # Pacote grande e pesado ao mesmo tempo.
        # Volume bem acima de 1_000_000 e massa >= 20.
        # Esperado: "REJECTED".
        result = sort(width=200, height=200, length=200, mass=25)
        # Conteúdo de result: string "REJECTED".
        self.assertEqual(result, "REJECTED")

    def test_borderline_just_below_volume_threshold(self):
        # Volume um pouco abaixo de 1_000_000 (999_999).
        # Não deve ser considerado volumoso.
        # Esperado: "STANDARD" (leve e não volumoso).
        result = sort(width=99, height=101, length=100, mass=10)
        # Conteúdo de result: string "STANDARD".
        self.assertEqual(result, "STANDARD")

    def test_borderline_just_below_mass_threshold(self):
        # Massa 19.99, ligeiramente abaixo de 20.
        # Não deve ser considerado pesado.
        # Esperado: "STANDARD".
        result = sort(width=10, height=10, length=10, mass=19.99)
        # Conteúdo de result: string "STANDARD".
        self.assertEqual(result, "STANDARD")


if __name__ == "__main__":
    # Permite rodar os testes com:
    # python -m unittest tests.test_package_sorter
    unittest.main()
