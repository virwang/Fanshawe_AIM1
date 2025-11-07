# FileName: YunJiung_Project01_DataScience
# Description: Process text files to extract 2–4 word n-grams and look up their definitions in WordNet.
# Author: Yun Jiung Wang
# Date: October 22 2025

import os
import re
import nltk
from nltk.corpus import wordnet as wn

# --- For table formatting (install via pip install tabulate) ---
try:
    from tabulate import tabulate
    USE_TABULATE = True
except ImportError:
    USE_TABULATE = False

# --- Download WordNet if not already available ---
try:
    wn.synsets("test")
except LookupError:
    nltk.download("wordnet")
    nltk.download("omw-1.4")

# --- Tokenize a sentence into words ---
def tokenize_sentence(sentence):
   
    # Tokenize a sentence into lowercase words, removing punctuation. 
    clean = re.sub(r"[^a-zA-Z\s]", "", sentence)
    tokens = clean.lower().split()
    return tokens

# --- Generate n-grams from tokens ---
def generate_ngrams(tokens, n):
    """
    Generate n-grams joined by underscores.
    """
    return ["_".join(tokens[i:i + n]) for i in range(len(tokens) - n + 1)]

# --- Look up WordNet definitions ---
def lookup_wordnet(ngram):
    """
    Look up definitions for a given n-gram in WordNet.
    """
    synsets = wn.synsets(ngram)
    if synsets:
        return [s.definition() for s in synsets]
    return None

# --- Process one file ---
def process_file(filepath):
    """
    Process one text file and return all n-grams found.
    """
    print(f"\n=== Processing file: {os.path.basename(filepath)} ===")

    with open(filepath, "r", encoding="utf-8") as f:
        text = f.read()

    sentences = re.split(r"[.!?]\s*", text.strip())
    all_ngrams = set()

    for n in range(2, 5):
        print(f"\n--- {n}-gram ---")  # show the current n-gram size
        table_data = []  # show as table

        for sentence in sentences:
            if not sentence:
                continue
            tokens = tokenize_sentence(sentence)
            ngrams = generate_ngrams(tokens, n)

            for ngram in ngrams:
                all_ngrams.add(ngram)
                definitions = lookup_wordnet(ngram)

                if definitions:
                    for d in definitions:
                        table_data.append([ngram, d])
                else:
                    table_data.append([ngram, "[No definition found]"])

        # --- Print as a table ---
        if USE_TABULATE:
            print(tabulate(table_data, headers=["n-gram", "Definition"], tablefmt="grid"))
        else:
            print(f"{'n-gram':30} | Definition")
            print("-" * 80)
            for row in table_data:
                print(f"{row[0]:30} | {row[1]}")
            print("-" * 80)

    return all_ngrams

# --- Main process ---
def main():
    """
    Main process: read all .txt files, extract n-grams, and find overlaps.
    """
    base_dir = os.path.dirname(os.path.abspath(__file__))
    folder = os.path.join(base_dir, "test_files")

    if not os.path.exists(folder):
        print(f"Folder '{folder}' not found. Please create it and add .txt files.")
        return

    txt_files = [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".txt")]
    if not txt_files:
        print(f"No .txt files found in folder '{folder}'.")
        return

     # Store which n-grams appear in which file
    ngram_to_files = {}

    for path in sorted(txt_files):
        filename = os.path.basename(path)
        ngrams = process_file(path)
        for ng in ngrams:
            if ng not in ngram_to_files:
                ngram_to_files[ng] = set()
            ngram_to_files[ng].add(filename)

    # Find n-grams appearing in multiple files
    repeated = {ng: files for ng, files in ngram_to_files.items() if len(files) > 1}

    print("\n=== N-grams appearing in more than one file ===")
    if repeated:
        table_data = []
        for ng, files in sorted(repeated.items()):
            # transform n-gram string back to spaced words
            ngram_str = ' '.join(ng)
            # transform set to sorted string
            files_str = ', '.join(sorted(files))
            table_data.append([ngram_str, files_str])

        # table format
        print(tabulate(
            table_data,
            headers=["N-gram", "Appears In Files"],
            tablefmt="grid"  
        ))
    else:
        print("No repeated n-grams found across files.")
    

if __name__ == "__main__":
    main()