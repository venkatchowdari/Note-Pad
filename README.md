# Simple Notepad

A basic notepad application built with Python and Tkinter that allows you to create, save, and load text files.

## Features

- Text editing with word wrap
- Save files as .txt
- Load existing .txt files
- Simple and clean interface

## Requirements

- Python 3.x
- Tkinter (usually comes with Python installation)

## Usage

1. Run the application:
```sh
python main.py
```

2. The notepad window will open with:
   - A text area for writing/editing
   - Save button - saves content to a .txt file
   - Load button - loads content from an existing .txt file

## File Operations

- **Save**: Click the "Save" button to save your text to a file. You'll be prompted to choose a location and filename.
- **Load**: Click the "Load" button to open an existing .txt file. The content will be displayed in the text area.

## Project Structure

- `main.py` - Contains the main application code with the `SimpleNotepad` class
- `test.txt` - Sample text