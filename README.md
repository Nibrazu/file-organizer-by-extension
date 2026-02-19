# File Organizer by Extension (Python)

A small Python utility that organizes files in the current directory into folders based on file extension (e.g. `jpg/`, `pdf/`, `mp3/`).  
It also includes a safe “undo” script that reverts only the folders created by the organizer.

> Both scripts operate on the **current working directory** (`os.getcwd()`), so run them inside the folder you want to organize.

## Requirements

Python 3.8+

No external dependencies (uses only the built-in os module)

## Files

- `in.py`  
  Organizes files by extension and creates a marker file named `.organized_by_in.py` inside each created extension folder.

- `out.py`  
  Reverts the organization **only** for folders that contain the marker file `.organized_by_in.py`.

## How it works

### Organize
- Iterates over items in the current directory
- Skips directories
- Skips: `.py` files, `README.md`, `.gitignore`
- Uses `os.path.splitext()` to extract the extension (safe with multiple `.` in filenames)
- Normalizes extensions to lowercase (e.g. `.JPG` → `jpg`)
- Creates the destination folder if needed
- Moves the file into the folder
- Creates/keeps a marker file in that folder for safe undo

### Undo (safe)
- Iterates over directories in the current folder
- Only processes folders containing `.organized_by_in.py`
- Moves files back to the root folder
- Skips files that would overwrite an existing name in the root folder
- Removes the marker and the now-empty folder

## Usage

### 1) Organize files
```bash
python3 in.py
```
### 2) Undo changes
```bash
python3 out.py
```