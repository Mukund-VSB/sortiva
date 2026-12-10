
# SORTIVA — Obsidian Edition

> Less clutter. More clarity.

![Python](https://img.shields.io/badge/Python-3.13-FFD43B?style=for-the-badge&logo=python&logoColor=black)
![CustomTkinter](https://img.shields.io/badge/CustomTkinter-GUI-F4C542?style=for-the-badge)
![Platform](https://img.shields.io/badge/Platform-Windows-0078D6?style=for-the-badge&logo=windows)
![Version](https://img.shields.io/badge/Version-1.0-success?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Functional-brightgreen?style=for-the-badge)

## Overview

**Sortiva** is a modern Python-based desktop application designed to simplify file organization by automatically categorizing files according to their extensions.

Featuring a premium Obsidian-inspired black and gold interface, geometric background textures, and an interactive dashboard, Sortiva transforms cluttered directories into structured, easy-to-navigate workspaces.

The application operates entirely locally, without requiring an internet connection, database, or external API for file organization.

## Features

- Automatic file categorization
- Premium black and gold Obsidian theme
- Geometric textured background
- Interactive dashboard with real-time category statistics
- File preview before organization
- Live filename search
- Category-based filtering
- Duplicate filename handling
- Automatic category folder creation
- Confirmation before moving files
- Organization summary and error reporting
- Local and offline file processing
- Live date and time display
- Keyboard shortcuts

## Screenshots

### Dashboard and File Preview

![Sortiva Dashboard](screenshots/dashboard.png)

### Successful File Organization

![Organization Complete](screenshots/organization.png)

## Supported File Categories

| Category | Supported Extensions |
|----------|----------------------|
| Images | JPG, JPEG, PNG, GIF, WEBP, SVG |
| Documents | PDF, DOCX, DOC, TXT, XLSX, PPTX, CSV |
| Videos | MP4, MKV, AVI, MOV |
| Audio | MP3, WAV, AAC, FLAC |
| Archives | ZIP, RAR, 7Z, TAR, GZ |
| Code Files | PY, JAVA, C, CPP, HTML, CSS, JS |
| Others | Unrecognized file extensions |

## Technologies Used

| Technology | Purpose |
|------------|---------|
| Python | Core programming language |
| CustomTkinter | Modern graphical user interface |
| Tkinter | Native GUI components and dialogs |
| Pathlib | File and directory handling |
| Shutil | File movement operations |
| Datetime | Live date and time display |
| Git | Version control |
| GitHub | Source code hosting |
| VS Code | Development environment |

## Project Structure

```text
Sortiva/
├── screenshots/
│   ├── dashboard.png
│   └── organization.png
├── backend.py
├── frontend.py
├── requirements.txt
├── README.md
└── .gitignore
```

### File Descriptions

- `backend.py` — Handles file categorization, duplicate filename protection, file preview, and organization.
- `frontend.py` — Contains the graphical interface, dashboard, search, filtering, and user interactions.
- `requirements.txt` — Lists the required Python dependency.
- `screenshots/` — Contains application screenshots.
- `.gitignore` — Excludes unnecessary local files from version control.

## Installation and Setup

### Prerequisites

- Python 3.13 recommended
- pip package manager
- Windows operating system
- Git (optional, for cloning the repository)

### Step 1: Download the Project

Clone or download this repository and open the project folder in your terminal or VS Code.

### Step 2: Create a Virtual Environment

```cmd
python -m venv .venv
```

### Step 3: Activate the Virtual Environment

Using Windows Command Prompt:

```cmd
.venv\Scripts\activate.bat
```

### Step 4: Install Dependencies

```cmd
python -m pip install -r requirements.txt
```

### Step 5: Launch Sortiva

```cmd
python frontend.py
```

## How to Use

1. Launch the Sortiva application.
2. Click **Browse** to select a directory.
3. Click **Preview** to inspect the available files.
4. Review the dashboard statistics and file categories.
5. Use the search bar or category filter to inspect specific files.
6. Click **Organize**.
7. Confirm the organization process.
8. Access the organized files in their respective category folders.

## How It Works

```text
Select Directory
       |
       v
Scan Available Files
       |
       v
Identify File Extensions
       |
       v
Assign File Categories
       |
       v
Display Preview and Statistics
       |
       v
User Confirmation
       |
       v
Create Category Folders
       |
       v
Move Files Safely
       |
       v
Display Organization Summary
```

## Keyboard Shortcuts

| Shortcut | Action |
|----------|--------|
| Ctrl + O | Select a folder |
| F5 | Preview selected folder |

## Privacy and Safety

- File processing takes place entirely on the user's device.
- No personal files are uploaded to external servers.
- Files are moved only after user confirmation.
- Duplicate filenames are handled by generating unique destination names.
- Existing subfolders are not recursively organized.
- File organization errors are reported to the user.

It is recommended to preview files before confirming organization and maintain backups of important documents.

## Testing and Validation

Sortiva was manually tested using seven sample files representing all supported file categories.

| Test Case | Result |
|-----------|--------|
| Application launch | Passed |
| Folder selection | Passed |
| File detection | Passed |
| File categorization | Passed |
| Preview functionality | Passed |
| Dashboard statistics | Passed |
| File organization | Passed |
| Destination folder verification | Passed |

### Organization Test Results

| Metric | Result |
|--------|--------|
| Total files detected | 7 |
| Files successfully organized | 7 |
| Category folders created | 7 |
| Errors encountered | 0 |
| Success rate for sample test | 100% |

## Future Enhancements

- Undo last organization
- Custom file categories
- Drag-and-drop support
- Organization history
- Storage usage analytics
- Duplicate file detection
- Additional interface themes
- Standalone executable version

## Learning Outcomes

This project demonstrates practical knowledge of:

- Python programming
- Object-oriented programming
- Graphical user interface development
- File system operations
- Modular frontend and backend architecture
- Exception handling
- Event-driven programming
- Version control using Git and GitHub

---

**SORTIVA | Obsidian Edition v1.0**

*Transform clutter into clarity.*
