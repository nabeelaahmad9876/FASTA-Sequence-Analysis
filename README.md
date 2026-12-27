# FASTA Sequence Analysis using Python

## Project brief
This project reads a DNA FASTA file and reports basic properties of every sequence:
- Sequence length (in base pairs)
- GC content percentage
- Counts of A, T, G and C
- Count of other/ambiguous characters

The FASTA file is parsed by the Python script (not manually).

## Files
- `fasta_analysis.py` — reusable FASTA parser and analysis script
- `sample.fasta` — small example DNA FASTA dataset
- `output.txt` — example report generated from `sample.fasta`

## Requirements
- Python 3.8 or later
- No external Python packages are required

## Run
Place your FASTA file in the same folder, then run:

```bash
python fasta_analysis.py sample.fasta
```

To choose a different input file and output filename:

```bash
python fasta_analysis.py my_sequences.fasta --output my_report.txt
```

The script prints the report and also saves it to `output.txt` (or the filename supplied with `--output`).

## How the calculations work
- Length = number of sequence characters.
- A, T, G and C composition = count of each nucleotide.
- GC content = `(G + C) / (A + T + G + C) * 100`.
- Ambiguous characters (for example, N) are counted separately and are not included in the GC percentage denominator.

## Example dataset
The included `sample.fasta` contains three short illustrative DNA sequences. Replace it with any valid DNA FASTA file to analyze another dataset.

## Limitations
This script is designed for DNA FASTA files. It reports nucleotide counts and does not perform protein-sequence analysis or biological interpretation.
