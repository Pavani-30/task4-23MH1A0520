# Custom CSV Parser (Reader & Writer)

## Project Overview
This project implements a **custom CSV (Comma-Separated Values) reader and writer from scratch in Python**, without relying on Python’s built-in `csv` module for parsing logic.

The goal of this project is to understand the low-level mechanics of CSV parsing, including handling:
- Comma-separated fields
- Fields enclosed in double quotes
- Escaped double quotes (`""`)
- Newline characters inside quoted fields
- Streaming file processing without loading the entire file into memory

The project also includes a **benchmarking script** to compare the performance of the custom implementation against Python’s standard `csv` module.

---

## Environment Setup and Installation

### Prerequisites
- Python 3.8 or higher
- Git Bash / Terminal
- No external Python libraries are required

### Setup Steps
1. Clone the repository:
```bash
git clone <your-repository-url>
cd <repository-folder>

