## Content
FieldCheck is a small Python package for calculating and summarizing NDVI (Normalized Difference Vegetation Index) measurements from red and near-infrared (NIR) band values.

## Project structure

fieldcheck-work/
├── README.md
├── pyproject.toml
├── data/
│   └── tiny.csv
├── examples/
│   └── compare_baseline.py
├── src/
│   └── fieldcheck/
│       ├── __init__.py
│       └── core.py
└── tests/

The main calculation functions are located in src/fieldcheck/core.py.

    ndvi_value() calculates the NDVI for an individual observation.
    summarize() filters values and calculates the total count, valid count and mean NDVI.
    __init__.py makes the package functions available for import.
    examples/compare_baseline.py demonstrates how to use the package.
    data/tiny.csv contains the sample measurement data.
    tests/ contains automated tests.

## Setup, tests and CLI commands

# Installation
Install the package in editable mode:
python -m pip install -e .

# Tests
Run the automated tests:
python -m pytest

The current test suite contains one test, which passes successfully.

# CLI usage

Display the available CLI options:
fieldcheck --help

Run an analysis:
fieldcheck data/tiny.csv --output report.json --verbose

The CLI successfully processes the input CSV file and writes the JSON report.

## Current observed result
INFO: Wrote report.json (5/8 valid)

Expected correct result
Total observations: 8
Usable observations: 4
Mean NDVI: 0.25

## Known defects

The current implementation reports five valid observations instead of four because the original summary logic does not implement all measurement usability criteria.

The remaining defects include:

Missing quality filtering (quality == 0).
Missing finite-value and band-range validation.
Incorrect valid-value counting because zero-valued NDVI observations are excluded.

The calculation and summary functions have been extracted into src/fieldcheck/core.py. The package structure improves modularity, reusability and testability compared with the original standalone script.

## Engineering improvements since Lab 1
Compared with the original standalone script, the following engineering improvements have been introduced:

    Modularity: The NDVI calculation and summary logic are separated into individual functions.
    Reusability: Functions can be imported and reused by other Python scripts.
    Testability: Individual functions can be tested independently.
    Package structure: The code is organized into a reusable Python package with a src/ layout.
    Separation of concerns: Calculation logic is separated from data loading and command-line execution.

Further improvements should include input validation, correct quality filtering, improved file handling and more comprehensive automated tests.

{
  "python": "3.12.11",
  "executable": "D:\\data\\02_Aufgabenpakete\\02_Promotion\\DLR\\GraduateProgram\\Software_Engineering\\research-software-participant-kit\\fieldcheck-work\\.venv\\Scripts\\python.exe",
  "in_virtual_environment": true,
  "packages": {
    "fieldcheck-workshop": "0.1.0",
    "numpy": "2.5.4",
    "pytest": "9.2.0",
    "ruff": "0.17.4"
  },
  "sha256": {
    "pyproject.toml": "b7fb86bfde8a42cabf6d1e0951de4860130530b75f2549a848c6c1ee3afffe7d",
    "uv.lock": "def123aecb6ca900f0fc3a7c651ff0ef5300e5a4f0898151a377b44611fec159",
    "data/tiny.csv": "72415845c44182941c2655807f28698805dc56c4632dc4e7b7b893fc25b4a205"
  }
}