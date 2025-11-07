'''
File: YunJiung_Lab04py
Author: Yun Jiung Wang
Date: October 2, 2025
Description: This script fulfills the requirements of Lab 3 for the course.
'''

# import libs
from gensim.models import KeyedVectors  # read word vectors
import time

# load txt file under the lab_dataFiles folder
FILE_PATH = 'lab_dataFiles/FastText100K.txt'

# -------------------------------
# Timer decorator
# -------------------------------
def timer(func):
    # monitor how long does each method take to execute
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"Function '{func.__name__}' executed in {end - start:.6f} seconds")
        return result
    return wrapper

# -------------------------------
# Functions
# -------------------------------

@timer
def handle_input(user_input):
    """Return stripped input if valid; otherwise return None."""
    if not user_input or user_input.strip() == "":
        return None
    return user_input.strip()

# Load FastText vectors from file.
@timer
def loadFile():    
    try:
        fastText = KeyedVectors.load_word2vec_format(FILE_PATH, binary=False)
        print("File loaded successfully.")
        return fastText
    except FileNotFoundError:
        print(f"Error: File '{FILE_PATH}' not found.")        
    except ValueError as ve:
        print(f"Error: File format issue - {ve}")
    except Exception as e:
        print(f"Unexpected error: {e}")    
    return None    

@timer
def find_similar(model, word, topn=5):
    """Given a word, find the top N most similar words using the model."""
    if word not in model:
        print(f"'{word}' not found in vocabulary.")
        return None
    
    results = model.most_similar(word, topn=topn)
    print(f"\nTop {topn} similar words to '{word}':")
    for w, score in results:
        print(f"  {w}: {score:.4f}")
    return results

# -------------------------------
# Main logic
# -------------------------------
def main():
    fast_text = None # Delayed load
    
    while True:
       user_input = input("Please enter the word, or press 'Enter' or 'Enter Blank' to quit: ")
       handle_result= handle_input(user_input)

       if not handle_result:
           print("handle_input error. Application ends.")
           break
       
       print("User Input: ",handle_result)

       # Load FastText only once
       if fast_text is None:
           print("start loading the file...")
           fast_text = loadFile()           
           if not fast_text:
                print("File loading failure. Application ends.")
                break
       
       # Find similar words
       find_similar(fast_text,handle_result)        
      

# -------------------------------
# Entry point
# -------------------------------      
if __name__ == "__main__":
    main()       