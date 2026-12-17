# Python Core – Homework 04

Practical Python assignments covering file handling, data processing, exception handling, dictionaries, and building an interactive command-line contact management application.

---

## Assignments

### 01. Salary Analysis

**File:** `HW_4.1.py`

A Python program that reads salary data from a text file and calculates the total and average salary of all developers. It processes the file line by line, validates the data format, skips empty or incorrect records, and handles file-related errors.

#### Topics Covered

- **File Handling:** `open()`, reading files, `with` statement, and UTF-8 encoding.
- **Path Management:** `pathlib` module and `Path` objects.
- **Data Processing:** reading files line by line and processing text data.
- **String Methods:** `.strip()` and `.split()`.
- **Type Conversion:** converting salary values from strings to integers using `int()`.
- **Exception Handling:** `try / except`, `ValueError`, `FileNotFoundError`, and general exception handling.
- **Arithmetic Operations:** calculating total and average values.
- **Functions:** parameters, return values, and tuple unpacking.
- **Module Execution:** `if __name__ == "__main__"`.

#### Practical Skills

- Reading structured data from a text file.
- Processing employee names and salary information.
- Calculating total and average salaries.
- Skipping empty lines and handling incorrectly formatted records.
- Handling missing files and other potential errors.
- Returning multiple calculated values as a tuple.
- Using `Path` to construct file paths relative to the script location.

---

### 02. Cat Information Processing

**File:** `HW_4.2.py`

A Python program that reads information about cats from a text file and converts each record into a dictionary. The program collects all valid records into a list of dictionaries, handles incorrectly formatted lines, and displays the information about each cat.

#### Topics Covered

- **File Handling:** `open()`, reading files, `with` statement, and UTF-8 encoding.
- **Path Management:** `pathlib` module and `Path` objects.
- **Data Processing:** reading files line by line and processing structured text.
- **String Methods:** `.strip()` and `.split()`.
- **Data Structures:** lists and dictionaries.
- **Exception Handling:** `try / except`, `ValueError`, `FileNotFoundError`, and general exception handling.
- **Dictionary Operations:** creating dictionaries, accessing values by keys, and storing records in a list.
- **Output:** formatted strings (f-strings) and displaying processed information.

#### Practical Skills

- Reading structured records from a text file.
- Extracting cat IDs, names, and ages from each line.
- Converting text records into dictionaries.
- Collecting multiple dictionaries in a list.
- Skipping empty lines and handling incorrectly formatted records.
- Handling missing files and other potential errors.
- Iterating over a list of dictionaries and displaying individual records.

---

### 03. Interactive Contact Management Assistant

**File:** `HW_4.4.py`

A Python command-line application that simulates a personal contact management assistant. It allows users to add new contacts, update existing phone numbers, search for contacts, display all saved contacts, and exit the application. The program uses a dictionary to store contact information and processes user commands through an interactive loop.

#### Topics Covered

- **Functions:** defining functions, parameters, return values, and function calls.
- **String Processing:** `.strip()`, `.split()`, `.lower()`, and string formatting.
- **Data Structures:** dictionaries, key-value pairs, and dictionary operations.
- **List Unpacking:** unpacking command arguments using `*args`.
- **Conditional Logic:** `if / elif / else`, membership operators (`in`), and compound conditions.
- **Loops:** `while` loops and continuous user interaction.
- **Input and Output:** `input()` and `print()`.
- **Data Validation:** checking the number of command arguments and validating user input.
- **Program Structure:** the `main()` function and `if __name__ == "__main__"`.

#### Practical Skills

- Building an interactive command-line application.
- Parsing user input into commands and arguments.
- Adding new contacts and updating existing records.
- Searching for phone numbers by contact name.
- Displaying all saved contacts.
- Validating commands and handling incorrect input.
- Managing contact information using a dictionary.
- Implementing a continuous interaction loop with exit commands.
- Organizing application logic into separate functions.

---

*More assignments will be added as the course progresses.*
