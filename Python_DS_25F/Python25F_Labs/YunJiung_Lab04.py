'''
File: YunJiung_Lab04py
Author: Yun Jiung Wang
Date: October 31, 2025
Description: This script fulfills the requirements of Lab 4 for the course.
'''

# import libs
import os
from pathlib import Path
from datetime import datetime

# ## create folder for the target files:
# def create_folder():
#     current_dir = Path.cwd()
#     folder_path = current_dir / "Python_25F"/ "Labs"
#     folder_path.mkdir(parents=True, exist_ok=True) # if the folder exits, then will not report exception

# ======================================================
# Section 1: File System Operations
# ======================================================
# Combine Task 1 & 2 into Section 1 
def section01():
    print("===== Section 1: File System Operations =====\n")
    task1()
    task2()
    print("===== Section 1 Ends =====\n")

# ======================================================
# Section 2: Practical File Manipulation
# ======================================================
# Combine Task 3 & 4 into Section 2
def section02():
    print("===== Section 2: Practical File Manipulation =====\n")
    task3()
    task4()    
    print("===== Section 2 Ends =====\n")   

# ======================================================
# Section 3: Practical File Manipulation
# ======================================================
# Combine Task 3 & 4 into Section 
def section03():
    print("===== Section 3:  File and Directory Queries =====\n")
    task5()
    task6()    
    print("===== Section 3 Ends =====\n")   


# -------------------------------
# Task1: Understanding File Paths 
# ---------------------------------
# This function displays:
# 1. The current working directory.
# 2. The absolute path of 'example.txt'.
# 3. The relative path to 'example.txt'.
# If 'example.txt' does not exist, it creates the file and writes "hello task1" inside.
def task1(file_name ="example.txt"):
    print("===== Task 1 start =====")

    """Display the current working directory."""
    current_dir = os.getcwd()
    print(f"Current Working Directory: {current_dir}")
  
    """Display the absolute path of a file named 'example.txt'."""
    # Create a Path object for 'example.txt'
    file_path = Path(file_name)

    # Check if file exists; if not, create and write to it
    if not file_path.exists():
        file_path.write_text("hello task1", encoding="utf-8")
        print("'example.txt' did not exist, so it was created and written with 'hello task1'.")
    else:
        print("'example.txt' already exists.")        
    
    # Get absolute path
    absolute_path = file_path.resolve()
    print("Absolute Path of 'example.txt':", absolute_path)

    # Get relative path (from current working directory)
    relative_path = file_path.relative_to(current_dir) if file_path.is_absolute() else file_path
    print("Relative Path to 'example.txt':", relative_path)
    
    # ======================================================
    # Explain the differences between absolute and relative paths:
    # ======================================================
    # An absolute path specifies the complete path from the root directory to the target file or directory.
    # A relative path specifies the path in relation to the current working directory or another specified directory.

    # ======================================================
    # How Path ensures platform independence:
    # ======================================================
    # Using pathlib.Path ensures platform independence by handling different path formats across operating systems
    # For example, it automatically uses the correct path separator (e.g., '/' for Unix/Linux and '\\' for Windows)

    print("\n===== Task 1 Ends  =====\n")


# Module Functions:
# ======================================================
# • Write a Python script to demonstrate the following functions from the os module:
#  o os.getcwd()
#  o os.chdir()
#  o os.makedirs()
#  • Explain what each function does and demonstrate their use clearly in your code. 
# What is the difference between os.makedirs() and os.mkdir()?
# ======================================================
def task2():
    print("===== Task 2 Starts =====\n")

    # --- os.getcwd() ---
    # Returns the current working directory as a string.
    current_dir = os.getcwd()
    print("Current Working Directory:", current_dir)

    #  ---  os.makedirs() ---
    # Creates a new directory. If intermediate folders don't exist, it creates them too.
    # Example: "lab04/temp"
    new_dir = "Python25F_Labs/Lab04"
    os.makedirs(new_dir, exist_ok=True)  # exist_ok=True prevents error if folder already exists
    print(f"Created directory (if not exist): {new_dir}")

    # --- os.chdir() ---
    # Changes the current working directory to another folder.
    os.chdir(new_dir)
    print("Changed Working Directory To:", os.getcwd())

    # --- Change back to original directory ---
    os.chdir(current_dir)
    print("Returned to Original Directory:", os.getcwd())

    # ----------------------------------------------------------
    # Explanation of each function:
    # ----------------------------------------------------------
    # os.getcwd(): Returns the current working directory (where the program is running).
    # os.chdir(): Changes the current working directory.
    # os.makedirs(): Creates directories recursively (creates all needed folders in one call).
    #
    # Difference between os.makedirs() and os.mkdir():
    # os.mkdir("a/b"):  Will fail if parent folder "a" does not exist.
    # os.makedirs("a/b"): Will creates both "a" and "b" if they don't exist automatically.
    # os.makedirs() is more flexible for nested folder creation.

    print("\n===== Task 2 Ends  =====\n")

# Task 3: File Listing and Directory Creation
# ======================================================
# 1. List all files and directories in the current directory.
# 2. Create a new directory called 'lab4_files' (only if it does not exist).
# 3. Print informative messages for each step.
# ======================================================
def task3():
    print("===== Task 3 Starts =====\n")
    # Get the current working directory
    current_dir = Path.cwd()

    # list all files and directories in the current directory
    print("----List all files and directories in your current directory.----")
    for obj in current_dir.iterdir():
        if obj.is_dir():
            print(f"[DIR]  {obj.name}")
        else:
            print(f"[FILE] {obj.name}")

     # --- Create 'lab4_files' directory if it doesn’t exist ---
    lab4_dir = current_dir / "lab4_files"
    if not lab4_dir.exists():
        lab4_dir.mkdir()
        print(f"\nDirectory 'lab4_files' created successfully.")
    else:
        print(f"\nDirectory 'lab4_files' already exists.")

    print(f"Full path to 'lab4_files': {lab4_dir.resolve()}")    
    print("\n===== Task 3 Ends  =====\n")

# ======================================================
# File Operations
# Write a Python program to:
#  o Create a text file named 'lab4_notes.txt' inside the 'lab4_files' directory.
#  o Write three lines of text to the file.
#  o Read and display each line separately.
#  o Handle exceptions gracefully (e.g., file not found or access issues).
# ======================================================
def task4():
    print("\n===== Task 4 Starts  =====\n")  

    try:
        # Define the directory and file path
        current_dir = Path.cwd()
        lab4_dir = current_dir / "lab4_files"
        file_path = lab4_dir / "lab4_notes.txt"

        # Ensure 'lab4_files' directory exists
        lab4_dir.mkdir(exist_ok=True)

        # --- Write three lines of text to the file ---
        with file_path.open("w", encoding="utf-8") as f:
            f.write("This is the first line of Lab 4 notes.\n")
            f.write("This is the second line of Lab 4 notes.\n")
            f.write("This is the third line of Lab 4 notes.\n")
        print(f"File '{file_path.name}' created and written successfully.\n")

        # --- Read and display each line separately ---
        print("Reading and displaying the file content:")
        with file_path.open("r", encoding="utf-8") as f:
            for i, line in enumerate(f, start=1):
                print(f"Line {i}: {line.strip()}")

    except FileNotFoundError:
        print("Error: The specified file or directory was not found.")
    except PermissionError:
        print("Error: You do not have permission to access this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")

    print("\n===== Task 4 Ends  =====\n")

# ======================================================
# Checking File Existence 
# ======================================================
#  Using pathlib, write a script that checks if the file 'lab4_notes.txt' exists in the 'lab4_files'
#  directory.
#   If it exists, print its size and last modification date.
#   If not, print a suitable error message.
def task5(file_name="lab4_notes.txt"):
    print("\n===== Task 5 Starts  =====\n")

    # Define the directory and file path using pathlib (platform-independent)
    lab4_dir = Path.cwd() / "lab4_files"
    file_path = lab4_dir / file_name  

      # Check if the file exists
    if file_path.exists():
        print(f"'{file_name}' exits in '{lab4_dir}'") 
       # Check if the path is a file or directory
        if file_path.is_file():
            print(f"'{file_path.name}' is a FILE.")
        elif file_path.is_dir():
            print(f"'{file_path.name}' is a DIRECTORY.")
        else:
            print(f"'{file_path.name}' is neither a regular file nor a directory.")

        # Get file statistics (metadata)
        stats = file_path.stat()

        # Retrieve file size and last modification time
        file_size = stats.st_size  # in bytes
        last_modified = datetime.fromtimestamp(stats.st_mtime)

        # Display information
        print(f"\nFile Found: {file_path.name}")
        print(f"Full Path: {file_path.resolve()}")
        print(f"File Size: {file_size} bytes")
        print(f"Last Modified: {last_modified.strftime('%Y-%m-%d %H:%M:%S')}")

    else:
        # Handle missing file
        print(f"Error: '{file_path.name}' does not exist in '{lab4_dir}'.")
        print("Please ensure Task 4 has created the file before running Task 5.")  


    print("\n===== Task 5 Ends  =====\n")

# ======================================================
# Directory Content Query: 
# ======================================================
# Explanation (in comments):
# pathlib provides platform independence for file paths.
# Path.stat() gives file metadata such as size and modification time.
# Using datetime.fromtimestamp() converts timestamps to readable format.
def task6(directory=Path.cwd()):
    print("\n===== Task 6 Starts  =====\n")

    print(f"Recursively listing all files under: {directory.resolve()}\n")

    file_count = 0  # record file numbers

    # use rglob('*') search for all files and folder
    for path in directory.rglob('*'):
        if path.is_file():  # only show files not folders
            print(f"File found: {path.resolve()}")
            file_count += 1

    print(f"\nTotal files found: {file_count}")  

    print("\n===== Task 6 Ends  =====\n")
  

if __name__ == "__main__":
    section01()
    section02()
    section03()