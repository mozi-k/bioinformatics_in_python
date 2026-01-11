from pathlib import Path


def readFile(file_path: str) -> list:
    """
    Docstring for readFile
    Reading a file and returning a list of lines

    :param file_path: File path
    :type file_path: str
    :return: A list of lines from the file
    :rtype: list
    """

    with open(file_path, "r") as f:
        return [l.strip() for l in f.readlines()]


def gc_content(seq: str):
    """
    Docstring for gc_content
    GC content in RNA/DNA

    :param seq: DNA/RNA sequence
    :type seq: str
    """
    return round(float((seq.count("C") + seq.count("G")) / len(seq)) * 100, 6)


# ===== Read data from file. (FASTA formatted file) =====
fasta_file = readFile(f"{Path(__file__).parent}/data/gc_content.txt")
fasta_dict = {}
fasta_label = ""

# ===== Clean/Prepare the data (Format for ease of you with our gc_content function) =====
# Converting FASTA/List file data into a dictionary
for line in fasta_file:
    if ">" in line:
        fasta_label = line
        fasta_dict[fasta_label] = ""
    else:
        fasta_dict[fasta_label] += line

# ===== Format the data (Store the data in a convenient way) =====
# ===== Run needed operation on the data (pass the data to our gc_content function) =====
# Using Dictionary Comprehension to generate a new dictionary with GC content value
result_dict = {key: gc_content(value) for (key, value) in fasta_dict.items()}

# Looking for max value in values() of our new dictionary
max_gc_key = max(result_dict, key=result_dict.get)

# === Collect results (Rosalind Submission in our case) =====
with open(f"{Path(__file__).parent}/data/gc_content_results.txt", "w") as f:
    f.writelines([f"{max_gc_key[1:]}\n", f"{result_dict[max_gc_key]}"])
