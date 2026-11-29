# Day 6: Protein Calculator - Advanced Protein Analysis

## Project Overview

In Day03, I developed a Python program that calculates the theoretical molecular weight and amino acid composition of protein sequences.

In Day04, I extended the project into a web application using Flask.

In Day05, I implemented unit tests using Python's built-in `unittest` framework to verify the protein analysis functions.

In Day06, I extended the Protein Calculator with two new features: GRAVY score calculation and a hydropathy profile visualization.

## Main Features

- Upload protein sequences using FASTA files.
- Calculate theoretical protein molecular weight.
- Calculate amino acid composition and percentages.
- Calculate the GRAVY score to estimate average protein hydrophobicity.
- Classify proteins as hydrophobic, hydrophilic, or neutral based on their GRAVY score.
- Calculate a sliding-window hydropathy profile using the Kyte-Doolittle scale.
- Display an interactive hydropathy plot using Chart.js.
- Handle invalid protein sequences.
- Run automated unit tests.

## New Features in Day06

### 1. GRAVY Score

The GRAVY (Grand Average of Hydropathicity) score represents the average hydropathy value of all amino acids in a protein sequence.

The calculation uses the Kyte-Doolittle hydropathy scale.

- Positive GRAVY score: the sequence is, on average, more hydrophobic.
- Negative GRAVY score: the sequence is, on average, more hydrophilic.
- GRAVY score close to zero: the average hydropathy is close to neutral.

### 2. Hydropathy Profile

A sliding-window algorithm was implemented to calculate the average hydropathy along the protein sequence.

The default window size is 19 amino acids.

The resulting profile is displayed as an interactive line graph using Chart.js.

The graph helps visualize hydrophobic and hydrophilic regions along the protein sequence.

## Project Structure

- `main.py` – Command-line application.
- `app.py` – Flask web application.
- `protein_logic.py` – Protein analysis and biological calculation functions.
- `test_protein_logic.py` – Unit tests.
- `proteins.fasta` – Example protein sequences.
- `templates/index.html` – HTML web interface and hydropathy plot.
- `requirements.txt` – Python dependencies.
- `README.md` – Project documentation.

## Technologies

- Python
- Flask
- HTML
- CSS
- JavaScript
- Chart.js
- unittest
- Git and GitHub

## Testing

Unit tests were implemented using Python's built-in `unittest` framework.

The tests cover:

- Molecular weight calculation.
- Amino acid composition.
- FASTA file parsing.
- Complete protein analysis.
- Empty and invalid sequences.
- GRAVY score calculation.
- Hydropathy profile calculation.
- Short sequences relative to the sliding-window size.

### Running the Tests

```bash
python3 -m unittest -v test_protein_logic
```

## Running the Application

Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the Flask application:

```bash
python3 app.py
```

Open the application in your browser:

```text
http://127.0.0.1:5000
```

Upload a FASTA file to analyze your protein sequence.

**Note:** The hydropathy plot uses Chart.js through a CDN, so an internet connection is required to load the