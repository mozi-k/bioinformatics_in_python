"""
DNA Toolkit file
"""

from typing import Dict
from structures import *
from collections import Counter

# import collections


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


def gc_content(seq: str) -> int:
    """GC content in RNA/DNA"""
    return round(((seq.count("C") + seq.count("G")) / len(seq)) * 100)


def gc_content_subsec(seq: str, k: int = 20) -> list[int]:
    """
    Docstring for gc_content_subsec.
    GC Content in a DNA/RNA sub-sequence length k, k=20 by default

    :param seq: DNA/RNA sequence
    :type seq: str
    :param k: Sub-sequence length
    :type k: int
    """

    res: list[int] = []

    for i in range(0, len(seq) - k + 1, k):
        subseq = seq[i : i + k]
        res.append(gc_content(subseq))

    return res


def translate_seq(seq: str, init_pos: int = 0) -> list[str]:
    """
    Docstring for translate_seq
    Transalates a DNA sequence into a aminoacid sequence

    :param seq: DNA sequence
    :type seq: str
    :param init_pos: Starting position of reading the reading frame
    :type init_pos: int
    :return: Returns a list of aminoacids
    :rtype: list[str]
    """

    return [DNA_Codons[seq[pos : pos + 3]] for pos in range(init_pos, len(seq) - 2, 3)]


def codon_usage(seq: str, aminoacid: str) -> dict[str, float]:
    """
    Docstring for codon_usage
    Provides the frequency of a given codon encoding in a DNA sequence

    :param seq: The DNA sequence
    :type seq: str
    :param aminoacid: The codon represented in a single letter e.g. L
    :type aminoacid: str
    :return: A dictionary representing the frequency of the codon. 
    :rtype: dict[str, float]
    """
    tmp_list: list[str] = []

    for i in range(0, len(seq) - 2, 3):
        if DNA_Codons[seq[i : i + 3]] == aminoacid:
            tmp_list.append(seq[i : i + 3])

    freq_dict: dict[str, float] = dict(Counter(tmp_list))
    total_weight: float = sum(freq_dict.values())

    for codon in freq_dict:
        freq_dict[codon] = round(freq_dict[codon] / total_weight, 2)

    return freq_dict
