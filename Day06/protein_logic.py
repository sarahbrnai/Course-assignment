# Amino acid molecular weights (Da)

amino_acids = {
    "A": 71.0788,
    "R": 156.1875,
    "N": 114.1038,
    "D": 115.0886,
    "C": 103.1388,
    "E": 129.1155,
    "Q": 128.1307,
    "G": 57.0519,
    "H": 137.1411,
    "I": 113.1594,
    "L": 113.1594,
    "K": 128.1741,
    "M": 131.1926,
    "F": 147.1766,
    "P": 97.1167,
    "S": 87.0782,
    "T": 101.1051,
    "W": 186.2132,
    "Y": 163.1760,
    "V": 99.1326
}

WATER_MASS = 18.0153


# Read protein sequences from a FASTA file
def parse_fasta_lines(lines):

    proteins = {}
    current_name = None

    for line in lines:

        line = line.strip()

        if not line:
            continue

        if line.startswith(">"):

            current_name = line[1:].strip()

            if not current_name:
                raise ValueError("Protein header cannot be empty.")

            proteins[current_name] = ""

        else:

            if current_name is None:
                raise ValueError("FASTA file must start with a header.")

            proteins[current_name] += line.upper()

    if not proteins:
        raise ValueError("No protein sequences found.")

    return proteins


def read_fasta(filename):

    with open(filename, "r", encoding="utf-8") as file:
        return parse_fasta_lines(file)


# Calculate protein molecular weight
def calculate_molecular_weight(sequence):

    sequence = sequence.upper()

    if not sequence:
        raise ValueError("Protein sequence is empty.")

    total_weight = WATER_MASS

    for amino_acid in sequence:

        if amino_acid not in amino_acids:
            raise ValueError("Invalid amino acid: " + amino_acid)

        total_weight += amino_acids[amino_acid]

    return total_weight


# Calculate amino acid composition
def calculate_amino_acid_composition(sequence):

    sequence = sequence.upper()

    if not sequence:
        raise ValueError("Protein sequence is empty.")

    composition = {}

    for amino_acid in sequence:

        if amino_acid not in amino_acids:
            raise ValueError("Invalid amino acid: " + amino_acid)

        composition[amino_acid] = composition.get(amino_acid, 0) + 1

    percentages = {}

    for amino_acid, count in composition.items():

        percentages[amino_acid] = round(
            count / len(sequence) * 100, 2
        )

    return percentages


# Analyze one protein
def analyze_protein(name, sequence):

    weight = calculate_molecular_weight(sequence)

    composition = calculate_amino_acid_composition(sequence)

    gravy = calculate_gravy(sequence)

    hydropathy_profile = calculate_hydropathy_profile(sequence)

    return {
        "name": name,
        "length": len(sequence),
        "weight": round(weight, 2),
        "composition": composition,
        "gravy": round(gravy, 2),
        "hydropathy_profile": hydropathy_profile
    }

HYDROPATHY_VALUES = {
    "A": 1.8,
    "R": -4.5,
    "N": -3.5,
    "D": -3.5,
    "C": 2.5,
    "Q": -3.5,
    "E": -3.5,
    "G": -0.4,
    "H": -3.2,
    "I": 4.5,
    "L": 3.8,
    "K": -3.9,
    "M": 1.9,
    "F": 2.8,
    "P": -1.6,
    "S": -0.8,
    "T": -0.7,
    "W": -0.9,
    "Y": -1.3,
    "V": 4.2
}


def calculate_gravy(sequence):
    """
    Calculate the GRAVY score of a protein sequence.
    """
    sequence = sequence.strip().upper()

    if not sequence:
        raise ValueError("Protein sequence cannot be empty")

    invalid_amino_acids = [
        aa for aa in sequence if aa not in HYDROPATHY_VALUES
    ]

    if invalid_amino_acids:
        raise ValueError("Invalid amino acids in protein sequence")

    total_hydropathy = sum(
        HYDROPATHY_VALUES[aa] for aa in sequence
    )

    return total_hydropathy / len(sequence)


def calculate_hydropathy_profile(sequence, window_size=19):
    """
    Calculate a sliding-window hydropathy profile
    using the Kyte-Doolittle scale.
    """
    sequence = sequence.strip().upper()

    if not sequence:
        raise ValueError("Protein sequence cannot be empty")

    if window_size < 1:
        raise ValueError("Window size must be positive")

    invalid_amino_acids = [
        aa for aa in sequence if aa not in HYDROPATHY_VALUES
    ]

    if invalid_amino_acids:
        raise ValueError("Invalid amino acids in protein sequence")

    window_size = min(window_size, len(sequence))

    profile = []

    for i in range(len(sequence) - window_size + 1):
        window = sequence[i:i + window_size]

        average = sum(
            HYDROPATHY_VALUES[aa] for aa in window
        ) / window_size

        profile.append(round(average, 3))

    return profile
