"""
DNA Toolkit file
"""

from typing import Dict
from structures import *
import collections


# Check the sequence to make sure it is a valid DNA String
def validate_seq(dna_seq: str):
    """Validate DNA sequence"""
    assert dna_seq is not None, "dna_seq is None"
    tmp_seq = dna_seq.upper()
    for nuc in tmp_seq:
        if nuc not in NUCLEOTIDES:
            return False

    return tmp_seq


def count_nuc_freq(dna_seq: str) -> Dict[str, int]:
    """Count nucleotides and their frequency."""
    # return dict(collections.Counter(dna_seq))

    tmp_freq_dict = {"A": 0, "C": 0, "G": 0, "T": 0}
    for nuc in dna_seq:
        tmp_freq_dict[nuc] += 1
    return tmp_freq_dict


def transcription(dna_seq: str) -> str:
    """DNA -> RNA Transcription. Replaces Thymine with Uracil"""
    return dna_seq.replace("T", "U")


def complement_seq(dna_seq: str) -> str:
    """Complement DNA sequence"""
    return "".join([DNA_REVERSED_COMPLEMENT_NUCLEOTIDES[nuc] for nuc in dna_seq])


def reverse_complement_seq(dna_seq: str) -> str:
    """Reverse complement DNA sequence"""

    # return "".join([DNA_REVERSED_COMPLEMENT_NUCLEOTIDES[nuc] for nuc in dna_seq])[::-1]

    # Pythonic Approach. A little bit faster
    mapping = str.maketrans("ATCG", "TAGC")
    return dna_seq.translate(mapping)[::-1]


def gc_content(seq: str):
    """GC content in RNA/DNA"""
    return round(((seq.count("C") + seq.count("G")) / len(seq)) * 100)


def gc_content_subsec(seq: str, k: int = 20) -> list:
    """
    Docstring for gc_content_subsec.
    GC Content in a DNA/RNA sub-sequence length k, k=20 by default

    :param seq: DNA/RNA sequence
    :type seq: str
    :param k: Sub-sequence length
    :type k: int
    """

    res = []

    for i in range(0, len(seq) - k + 1, k):
        subseq = seq[i : i + k]
        res.append(gc_content(subseq))

    return res
