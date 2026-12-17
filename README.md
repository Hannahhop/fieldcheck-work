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

# Setup
Requirements:

    Python
    uv

Install the project dependencies using the lockfile:
uv sync --locked

# Installation
Install the package in editable mode:
python -m pip install -e .

# Tests
Run the complete test suite:
uv run --locked pytest -q

The tests cover:

    Positive, negative and zero NDVI values
    Invalid quality codes
    Non-finite band values
    Out-of-range band values
    Zero denominator
    Summary calculations


# Run the analysis

Analyze the example CSV file:
uv run --locked fieldcheck data/tiny.csv --output reports/fresh.json

Inspect individual observations:
uv run --locked python examples/inspect_rows.py

# Measurement rules

An observation is usable when:

    Quality equals 0.
    Red and NIR are finite numbers.
    Both bands are within the interval [0, 1].
    The sum of Red and NIR is greater than zero.

Quality code 1 excludes an observation. Unknown quality codes raise a ValueError.

The NDVI calculation is:
NDVI=NIR−RedNIR+Red

Invalid observations return NaN.

# Expected result

For data/tiny.csv:
Metric	Expected result
Total observations	8
Usable observations	4
Mean NDVI	0.25

# Fresh clone verification

To verify the project independently:
powershell

git clone . ../fieldcheck-check
cd ../fieldcheck-check
uv sync --locked
uv run --locked pytest -q
uv run --locked fieldcheck data/tiny.csv --output reports/fresh.json
git rev-parse HEAD

The fresh clone should install successfully, pass all tests and produce a report with:

    n_total: 8
    n_valid: 4
    mean_ndvi: approximately 0.25