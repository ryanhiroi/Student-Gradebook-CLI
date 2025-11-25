# Student Gradebook CLI

## Introduction
This is a Command-Line Interface (CLI) application developed in Python to help students manage their academic records. The application supports adding, updating, and removing courses, as well as calculating Weighted GPA. All data is persistent and stored in a JSON file.

## Features
- **Course Management:** Add, update, and delete courses. The system checks for duplicate course codes and validates numeric inputs (credits and scores).
- **View Gradebook:** Display the list of courses in a structured, aligned table format.
- **GPA Calculation:** Compute the overall Weighted GPA and GPA by specific semesters (e.g., HK1, HK2).
- **Data Persistence:** Automatically load data from `gradebook.json` on startup and save data upon exit.

## Project Structure
The source code is organized into three modules:
- `main.py`: Handles the main menu and user interaction.
- `manager.py`: Contains logical functions for finding courses and calculating GPA.
- `storage.py`: Handles file I/O operations (reading and writing JSON files).

## Installation and Usage
1. Ensure Python 3.x is installed.
2. Download the source code to your machine.
3. Open a terminal in the project folder.
4. Run the command:
   ```bash
   python main.py