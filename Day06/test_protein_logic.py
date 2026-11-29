
import unittest

from protein_logic import (
    calculate_molecular_weight,
    calculate_amino_acid_composition,
    parse_fasta_lines,
    analyze_protein,
    calculate_gravy,
)


class TestProteinLogic(unittest.TestCase):

    # Original 9 tests

    def test_molecular_weight(self):
        result = calculate_molecular_weight("A")
        self.assertAlmostEqual(result, 89.0941, places=3)

    def test_amino_acid_composition(self):
        result = calculate_amino_acid_composition("AACC")
        self.assertEqual(result["A"], 50.0)
        self.assertEqual(result["C"], 50.0)

    def test_parse_fasta_lines(self):
        lines = [
            ">Protein_1",
            "ACDE",
            ">Protein_2",
            "FGHI"
        ]

        result = parse_fasta_lines(lines)

        self.assertEqual(result["Protein_1"], "ACDE")
        self.assertEqual(result["Protein_2"], "FGHI")

    def test_analyze_protein(self):
        result = analyze_protein("Test", "AC")

        self.assertEqual(result["name"], "Test")
        self.assertEqual(result["length"], 2)
        self.assertAlmostEqual(result["weight"], 192.21, places=1)
        self.assertIn("composition", result)
        self.assertAlmostEqual(result["gravy"], 2.15, places=2)

    def test_empty_sequence(self):
        with self.assertRaises(ValueError):
            calculate_molecular_weight("")

    def test_invalid_amino_acid(self):
        with self.assertRaises(ValueError):
            calculate_molecular_weight("AX")

    def test_empty_fasta(self):
        with self.assertRaises(ValueError):
            parse_fasta_lines([])

    def test_fasta_without_header(self):
        with self.assertRaises(ValueError):
            parse_fasta_lines(["ACDEFG"])

    def test_invalid_amino_acid_composition(self):
        with self.assertRaises(ValueError):
            calculate_amino_acid_composition("ACX")

    # New 4 GRAVY tests

    def test_calculate_gravy_positive(self):
        result = calculate_gravy("IIII")
        self.assertEqual(result, 4.5)

    def test_calculate_gravy_negative(self):
        result = calculate_gravy("RRRR")
        self.assertEqual(result, -4.5)

    def test_calculate_gravy_empty_sequence(self):
        with self.assertRaises(ValueError):
            calculate_gravy("")

    def test_calculate_gravy_invalid_sequence(self):
        with self.assertRaises(ValueError):
            calculate_gravy("ABZX")

    
    def test_calculate_hydropathy_profile(self):
        from protein_logic import calculate_hydropathy_profile

        result = calculate_hydropathy_profile("IIII", window_size=2)

        self.assertEqual(result, [4.5, 4.5, 4.5])

    def test_hydropathy_profile_short_sequence(self):
        from protein_logic import calculate_hydropathy_profile

        result = calculate_hydropathy_profile("II", window_size=19)

        self.assertEqual(result, [4.5])

if __name__ == "__main__":
    unittest.main()
