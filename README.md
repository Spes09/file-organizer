# Smart File Organizer

A Python command-line tool that automatically organizes files into categorized folders based on their file extensions.

## The Problem

Folders such as Downloads often become cluttered with different types of files, including documents, images, videos, and archives. Finding specific files becomes difficult, and manually organizing them takes time and effort.

I built this project to simplify file management by automatically sorting files into appropriate folders while allowing users to preview changes before organizing.

## Demo

[Watch the Video Walkthrough](https://youtu.be/fxT_tattmTs)

## How It Works

The Smart File Organizer follows these steps:

1. From the startup menu, the user chooses to organize a directory or customize category settings.
2. When organizing, the user enters a target directory path and the program scans its top-level files.
3. Each file is categorized based on its extension using customizable rules stored in `config.json`.
4. The program displays a preview of the proposed file movements.
5. The user confirms or cancels the operation (if confirmation is enabled in `config.json`).
6. If confirmed, the program creates category folders and moves the files without overwriting duplicates.
7. The program displays a summary report of the completed operations.

By default, files are organized into categories defined in `config.json`:

- **Documents:** `.pdf`, `.docx`, `.txt`, `.doc`
- **Images:** `.jpg`, `.jpeg`, `.png`, `.gif`
- **Videos:** `.mp4`, `.mov`, `.avi`
- **Music:** `.mp3`, `.wav`
- **Archives:** `.zip`, `.rar`, `.7z`
- **Executable:** `.exe`
- **Other:** Files with unrecognized extensions

The program also prevents existing files from being overwritten by generating unique filenames (e.g., `homework_1.pdf`) when duplicates are found.

### System Diagram

![System diagram](docs/diagram.png)

## Eisenhower Matrix

The following matrix prioritizes project features based on their importance and urgency.

|  | **Urgent** | **Not Urgent** |
|---|---|---|
| **Important** | **DO (MVP)**<br>1. Scan a user-selected directory.<br>2. Categorize files by extension.<br>3. Create category folders and move files.<br>4. Preview planned changes and request user confirmation.<br>5. Prevent overwriting files with duplicate names. | **SCHEDULE (Future Plans)**<br>1. Allow users to customize file categories.<br>2. Add an undo feature to reverse file movements.<br>3. Organize files by creation or modification date.<br>4. Develop a graphical user interface (GUI). |
| **Not Important** | **DELEGATE**<br>1. Use Python's `pathlib` for directory navigation.<br>2. Use Python's `shutil` for moving files.<br>3. Use Python's `logging` module for operation logs.<br>4. Use `unittest` for automated testing. | **DELETE**<br>1. Cloud storage integration.<br>2. AI-powered file content recognition.<br>3. Automatic background organization. |

### Prioritization Explanation

- **DO:** Essential features required for the core functionality of the application.
- **SCHEDULE:** Useful improvements developed after the MVP is completed.
- **DELEGATE:** Existing Python libraries and tools handle these tasks instead of implementing everything from scratch.
- **DELETE:** Features that add unnecessary complexity and are outside the scope of this project.

## Tech Stack

- **Language:** Python 3
- **Libraries:**
  - `pathlib`: Navigate directories and inspect file paths.
  - `shutil`: Move files between directories.
  - `json`: Load and save customizable file category settings.
  - `unittest`: Test program functionality.
- **External Tools:**
  - Git and GitHub: Version control and project hosting.
  - Visual Studio Code: Code editing and development.
- **Data Storage:**
  - Local filesystem for directory scanning and file movement.
  - `config.json` for storing persistent category mappings and user preferences.

## Setup

### Requirements

- Python 3.9 or newer
- Git
- A terminal or command prompt

### Installation

Clone the repository and navigate into the project folder:

```bash
git clone https://github.com/Spes09/file-organizer
cd file-organizer
```

No external Python packages are required because the project uses Python's standard library.

## Usage

Run the program from your terminal:

```bash
python organizer.py
```

Use the interactive menu to organize a directory (`1`), customize file categories and confirmation settings (`2`), or exit (`3`).

### Example Input and Output: Organizing a Directory

```text
===== SMART FILE ORGANIZER =====
[1] Organize a directory
[2] Customize categories
[3] Exit

Choose an option (1-3): 1

Enter directory path: C:\Users\YourName\Downloads

Found 5 files.

========== ORGANIZATION PREVIEW ==========
homework.pdf -> Documents/homework.pdf
photo.jpg -> Images/photo.jpg
video.mp4 -> Videos/video.mp4
project.zip -> Archives/project.zip
unknown.xyz -> Other/unknown.xyz

==========================================
Total files to organize: 5

Proceed with organization? (y/n): y

========== ORGANIZATION COMPLETE ==========

Files organized: 5

Documents: 1
Images: 1
Videos: 1
Archives: 1
Other: 1

Operation completed successfully!
============================================
```

**Resulting folder structure:**

```text
Downloads/
├── Documents/
│   └── homework.pdf
├── Images/
│   └── photo.jpg
├── Videos/
│   └── video.mp4
├── Archives/
│   └── project.zip
└── Other/
    └── unknown.xyz
```

### Customizing Categories

Select option `[2]` from the main menu to add new categories or extensions, remove extensions, or toggle the confirmation prompt (changes are saved automatically to `config.json`):

```text
========== CURRENT SETTINGS ==========
Documents: .pdf, .docx, .txt, .doc
Images: .jpg, .jpeg, .png, .gif
Videos: .mp4, .mov, .avi
Music: .mp3, .wav
Archives: .zip, .rar, .7z
Executable: .exe
Other category: Other
Ask confirmation: True
======================================

[1] Add category or extension
[2] Remove extension
[3] Toggle confirmation prompt
[4] Back

Choose an option (1-4): 1
Enter category name: Code
Enter file extension (e.g. .py): .py

Added .py to Code.
```

### Running Automated Tests

Run the unit test suite from the project root:

```bash
python -m unittest discover tests
```

## Roadmap

### MVP
- [x] Scan a user-selected directory
- [x] Categorize files by extension
- [x] Preview planned changes and request user confirmation
- [x] Create category folders and move files
- [x] Prevent overwriting files with duplicate names
- [x] Display summary report of organized files

### Schedule Quadrant Features
- [x] Allow users to customize file categories and settings via an interactive CLI menu (`config.json`)
- [ ] Add an undo feature to reverse file movements
- [ ] Organize files by creation or modification date
- [ ] Develop a graphical user interface (GUI)

## Project Structure

```text
file-organizer/
├── organizer.py
├── config.json
├── README.md
├── .gitignore
├── docs/
│   ├── eisenhower-matrix.pdf
│   └── diagram.png
└── tests/
    ├── __init__.py
    └── test_organizer.py
```

## Author

Khoi Pham
