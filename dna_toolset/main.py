from DNAToolkit import *
import random

rnd_dna_seq = "".join([random.choice(NUCLEOTIDES) for _ in range(50)])
validated_dna_seq = validate_seq(rnd_dna_seq)

if validated_dna_seq:
    print(f"\nDNA Sequence: {validated_dna_seq}\n")
    print(f"[1] + Sequence Length: {len(validated_dna_seq)}\n")
    print(f"[2] + Nucleotide Frequency: {count_nuc_freq(validated_dna_seq)}\n")

    print(f"[3] + DNA/RNA Transcription: {transcription(validated_dna_seq)}\n")

    print(f"[4] + DNA Sequence + Reverse Complement: \n5' {validated_dna_seq} 3'")
    print(f"   {''.join(['|' for _  in range(len(validated_dna_seq))])}")
    print(f"3' {complement_seq(validated_dna_seq)} '5  [Complement]")
    print(f"5' {reverse_complement_seq(validated_dna_seq)} '3  [Reverse Complement]\n")

    print(f"[5] + GC Content: {gc_content(validated_dna_seq)}%\n")

    print(
        f"[6] + GC Content in Subsection k=5: {gc_content_subsec(seq=validated_dna_seq, k=5)}\n"
    )

    print(
        f"[7] + Aminoacid sequence from DNA: {translate_seq(seq=validated_dna_seq, init_pos=0)}\n"
    )
    print(
        f"[8] + Codon frequency (L): {codon_usage(seq=validated_dna_seq, aminoacid="L")}\n"
    )
else:
    print("Invalid DNA sequence")
