#!/usr/bin/env python3
"""
FASTA Sequence Analyzer
Reads DNA sequences from a FASTA file and reports length,
GC content, and nucleotide composition for every sequence.
"""

from collections import Counter
import argparse
from pathlib import Path
import sys

DNA_BASES = ("A", "T", "G", "C")


def parse_fasta(file_path):
    """Read a FASTA file and return {sequence_name: sequence}."""
    sequences = {}
    current_name = None
    sequence_parts = []

    with open(file_path, "r", encoding="utf-8") as fasta_file:
        for line_number, raw_line in enumerate(fasta_file, start=1):
            line = raw_line.strip()

            if not line:
                continue

            if line.startswith(">"):
                if current_name is not None:
                    sequences[current_name] = "".join(sequence_parts)

                current_name = line[1:].strip()
                if not current_name:
                    raise ValueError(
                        f"Missing sequence name in FASTA header at line {line_number}."
                    )
                if current_name in sequences:
                    raise ValueError(f"Duplicate FASTA header: {current_name}")
                sequence_parts = []
            else:
                if current_name is None:
                    raise ValueError(
                        f"Sequence data found before the first FASTA header "
                        f"(line {line_number})."
                    )

                # Remove spaces within sequence lines and normalize to uppercase.
                sequence_parts.append("".join(line.split()).upper())

    if current_name is not None:
        sequences[current_name] = "".join(sequence_parts)

    if not sequences:
        raise ValueError("No FASTA sequences were found in the input file.")

    return sequences


def analyze_sequence(sequence):
    """Calculate sequence length, base counts, and GC percentage."""
    counts = Counter(sequence)
    length = len(sequence)
    a, t, g, c = (counts[base] for base in DNA_BASES)
    valid_bases = a + t + g + c

    gc_percent = ((g + c) / valid_bases * 100) if valid_bases else 0.0

    return {
        "length": length,
        "A": a,
        "T": t,
        "G": g,
        "C": c,
        "other": length - valid_bases,
        "gc_percent": gc_percent,
    }


def format_report(sequences):
    """Build a readable text report for all sequences."""
    lines = ["FASTA SEQUENCE ANALYSIS", "=" * 24]

    for name, sequence in sequences.items():
        result = analyze_sequence(sequence)
        lines.extend([
            "",
            f"Sequence: {name}",
            f"Length: {result['length']} bp",
            f"GC content: {result['gc_percent']:.2f}%",
            "Base composition:",
            f"  A: {result['A']}",
            f"  T: {result['T']}",
            f"  G: {result['G']}",
            f"  C: {result['C']}",
            f"  Other/ambiguous: {result['other']}",
        ])

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="Analyze DNA sequences in a FASTA file."
    )
    parser.add_argument(
        "fasta_file",
        nargs="?",
        default="sample.fasta",
        help="Path to an input FASTA file (default: sample.fasta).",
    )
    parser.add_argument(
        "-o", "--output",
        default="output.txt",
        help="Path for saving the report (default: output.txt).",
    )
    args = parser.parse_args()

    fasta_path = Path(args.fasta_file)
    output_path = Path(args.output)

    if not fasta_path.is_file():
        print(f"Error: input file not found: {fasta_path}", file=sys.stderr)
        return 1

    try:
        sequences = parse_fasta(fasta_path)
        report = format_report(sequences)
    except (OSError, ValueError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 1

    print(report)
    output_path.write_text(report + "\n", encoding="utf-8")
    print(f"\nReport saved to: {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
