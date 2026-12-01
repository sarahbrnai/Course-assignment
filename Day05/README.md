# Day 5:
## Unit Testing

Unit tests were implemented to verify the business logic of the Protein Calculator application.

The tests were written using Python's built-in unittest framework.

### Tested Functions
- calculate_molecular_weight()
- calculate_amino_acid_composition()
- parse_fasta_lines()
- analyze_protein()

### Test Coverage
A total of 9 unit tests were implemented to verify:

1. Correct molecular weight calculation.
2. Correct amino acid composition.
3. FASTA file parsing.
4. Complete protein analysis.
5. Empty protein sequence handling.
6. Invalid amino acid handling.
7. Empty FASTA file handling.
8. FASTA files without headers.
9. Invalid amino acids during composition calculation.

### Running the Tests

To run the tests, execute:

```bash
python3 -m unittest -v test_protein_logic
```

All 9 tests passed successfully.
