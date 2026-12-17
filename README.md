FieldCheck is a small Python package for calculating and summarizing NDVI (Normalized Difference Vegetation Index) measurements from red and near-infrared (NIR) band values.

1. Project structure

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


2. Setup and installation

Create a virtual environment:
python -m venv .venv

Activate it on Windows:
.venv\Scripts\Activate.ps1

Install the package in editable mode:
python -m pip install -e .

3. Test and execution commands

Run the automated tests:
python -m pytest

Run the baseline comparison example:
python examples/compare_baseline.py

Display the CLI help, if the CLI entry point is configured:
fieldcheck --help

All commands should be executed from the project root directory.

4. NDVI calculation and expected result

The NDVI calculation is implemented in src/fieldcheck/core.py.

The formula is:
NDVI = (NIR - Red) / (NIR + Red)

A measurement is considered usable if:

    Quality equals 0.
    Red and NIR values are finite.
    Both band values are within the range [0, 1].
    The sum of Red and NIR is greater than zero.

For the supplied dataset data/tiny.csv, the expected correct result is:
text

Total observations: 8
Usable observations: 4
Mean NDVI: 0.25

5. Supplied components

The exercise provides the initial project structure, sample CSV dataset, package interface and supporting CLI/example code.

The calculation was extracted from the original standalone analysis script into reusable functions:

    ndvi_value() contains the calculation for one observation.
    summarize() contains the filtering, counting and mean calculation.

The supplied function interfaces and boundaries help separate the calculation logic from the command-line interface.

6. Known defects

The current implementation still preserves some defects from the original script:

    Missing quality filtering: Observations with quality equal to 1 are not yet excluded.
    Missing range validation: Red and NIR values outside [0, 1] are not rejected.
    Incorrect valid count: The summary counts non-zero NDVI values instead of all usable observations.
    Incomplete measurement validation: The summary only checks whether NDVI values are finite and does not implement all measurement usability criteria.

These defects can lead to incorrect summary statistics.

Original tiny-data behavior preserved: total=8 valid=5 mean=0.183333
This preserves known defects. It does not establish a correct analysis

The expected result of 8 total observations, 4 usable observations and a mean NDVI of 0.25 represents the target behavior after these defects are corrected.

7. Engineering improvements since Lab 1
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