# Macro Processor (Two-Pass)

This project implements a two-pass macro processor for assembly-like programs.

## Features
- Pass 1 creation of:
  - MNT (Macro Name Table)
  - MDT (Macro Definition Table)
  - ALA Pass 1
- Pass 2 macro expansion
- Supports nested macros
- Supports labels before macro calls
- Displays expanded code and tables in UI

## Technologies Used
Backend: Python (Flask)
Frontend: HTML, CSS, JavaScript

## How to Run

Install dependencies:
pip install flask

Run server:
python app.py

Open browser:
http://127.0.0.1:5000

## Example Macro

MACRO
INCR &A
LOAD &A
ADD =1
STORE &A
MEND