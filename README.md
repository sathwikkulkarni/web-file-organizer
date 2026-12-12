# 🗂️ Python & Streamlit File Organizer

A dual-mode file organization tool built with Python that automatically sorts messy files into categorized folders (`Images`, `Documents`, `Videos`, `Audio`, `Archives`, and `Others`) with built-in duplicate filename protection.

Includes both a **Command-Line (CLI) script** for local folders and an interactive **Streamlit Web App** for batch-sorting files into a downloadable `.zip` archive.


🚀 **Live Demo:** [sathwik-file-organizer.streamlit.app](https://sathwik-file-organizer.streamlit.app)

## Features
- **Smart Extension Routing:** Automatically categorizes files by extension into clean subfolders.
- **Duplicate Protection:** Prevents accidental overwrites by auto-renaming duplicate files (`file_1.ext`, `file_2.ext`).
- **CLI Mode (`Organize.py`):** Organizes any local directory directly on your machine using Python's built-in `os` and `shutil` modules.
- **Web App Mode (`app.py`):** Drag-and-drop multiple files in your browser and download the sorted folder structure as `organized_files.zip`.

## Project Structure
```text
├── app.py              # Streamlit web application
├── Organize.py         # Local CLI folder organizer
├── requirements.txt    # Python dependencies for web deployment
└── README.md           # Project documentation
