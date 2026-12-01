# File Organizer

A Python automation project that organizes files into categorized folders based on their file extensions.

This project was developed as part of the **Datheon Python Programming Internship**. It demonstrates how Python can automate everyday file-management tasks using built-in modules.

## Project Overview

The File Organizer scans a specified source folder, identifies files by their extensions, and moves them into corresponding category folders.

Instead of manually sorting files, the program automates the process and provides a summary of the files successfully moved and those skipped.

## Features

- **Automatic File Categorization:** Sorts files into Documents, Images, Audio, Videos, Archives, and Others.
- **Duplicate Filename Handling:** Prevents existing files from being overwritten by generating unique filenames.
- **Automatic Folder Creation:** Creates category folders when they do not already exist.
- **Unknown Extension Support:** Places unrecognized file types into an Others folder.
- **Input Validation:** Checks whether the source folder exists and whether the supplied path is a directory.
- **Error Handling:** Handles common file-operation errors, including permission and operating-system errors.
- **Operation Summary:** Displays the number of files successfully moved and files skipped.

## Project Structure

```text
File_Organizer/
│
├── organizer.py
├── README.md
├── sample_files/       # Local test files
└── Organized_Files/    # Generated output folders
```

The `sample_files` and `Organized_Files` directories are used for local testing and are not intended to be included in the GitHub repository.

## File Categories

The program uses a dictionary to associate file extensions with their respective categories.

| Category | Supported Extensions |
|---|---|
| Documents | .pdf, .doc, .docx, .txt, .xlsx, .pptx |
| Images | .jpg, .jpeg, .png, .gif, .webp |
| Audio | .mp3, .wav, .aac |
| Videos | .mp4, .mkv, .mov |
| Archives | .zip, .rar, .7z |
| Others | Unrecognized extensions |

File extensions are converted to lowercase before categorization, allowing uppercase extensions such as `.JPG` to be recognized.

## Requirements

- Python 3.x
- Visual Studio Code or another Python-compatible editor

The project uses Python's standard library, so no external packages are required.

## How to Run

1. Clone or download the repository.
2. Open the `File_Organizer` directory in your code editor.
3. Ensure a folder named `sample_files` exists alongside `organizer.py`.
4. Place files you want to organize inside `sample_files`.
5. Open a terminal in the `File_Organizer` directory.
6. Run:

```bash
python organizer.py
```

The program will scan the source folder, create the required category folders inside `Organized_Files`, and move supported and unsupported files into their respective categories.

## Example Output

```text
Starting File Organizer...
Source folder: .../File_Organizer/sample_files
Destination folder: .../File_Organizer/Organized_Files

Moved: notes.txt -> Documents/
Moved: PHOTO.JPG -> Images/
Moved: music.mp3 -> Audio/
Moved: backup.zip -> Archives/

========== ORGANIZATION SUMMARY ==========
Files successfully moved: 4
Files skipped: 0
==========================================
```

The actual output depends on the files present in the source folder.

## Python Concepts Demonstrated

This project applies several fundamental Python concepts:

- Dictionaries for mapping file extensions to categories.
- Functions for organizing code into reusable components.
- Sets for collecting unique folder categories.
- Loops for iterating through files and categories.
- Conditional statements for validation and decision-making.
- `pathlib` for handling filesystem paths.
- `os.scandir()` for scanning directory contents.
- `shutil.move()` for moving files.
- Exception handling with `try` and `except`.
- Counters for tracking program results.
- The `if __name__ == "__main__"` execution guard.

## Testing

The project was manually checked using sample files and different filesystem conditions.

The checks performed included:

- Moving files into their expected categories.
- Handling duplicate filenames without overwriting existing files.
- Recognizing uppercase file extensions.
- Handling an empty source directory.
- Detecting a missing source directory.
- Detecting a source path that points to a file rather than a directory.
- Categorizing an unrecognized file extension under Others.

Permission-related errors and some additional edge cases are handled in the code but have not been independently verified through manual testing.

## Current Limitations

- The program scans files in the source folder's top level; it does not recursively organize files inside nested directories.
- The supported file extensions are limited to those defined in the `FILE_CATEGORIES` dictionary.
- The source and destination folders are currently configured within `main()`.

## Learning Outcome

This project provided practical experience with Python file handling, directory management, automation, path manipulation, and exception handling.

It demonstrates how Python's standard library can be used to build a useful command-line automation tool.