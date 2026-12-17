# Lab 1: review of the ad hoc script

## Run evidence

- Python version and working directory:
D:\data\02_Aufgabenpakete\02_Promotion\DLR\GraduateProgram\Software_Engineering\research-software-participant-kit\fieldcheck-work
python 3.14
- Exact command and input: 
python analysis.py
- Observed output or full error: 
total: 8 valid: 5 mean: 0.18333333333333335
{"n_total": 8, "n_valid": 5, "mean_ndvi": 0.18333333333333335}
- Expected result, using the exercise rules: 
total observations = 8
usable observations = 4
mean NDVI = 1.0 / 4 = 0.25
- Does a second person reproduce this observation?

## Issue inventory

Record at least four issues: at least one correctness defect and at least two
issues affecting maintainability, reproducibility, usability, or testability.
Distinguish an observed failure from a risk you found by reading the code.

| Issue | Evidence (line, command, or output) | Consequence for a user or maintainer | Priority and reason | Proposed improvement |
| --- | --- | --- | --- | --- |
| incorrect valid value count | 25 | A legitimate NDVI value of 0 is incorrectly excluded. The reported n_valid is therefore wrong whenever a valid observation equals zero | misleading report - high | n = len(valid_values) |
| quality read but never used| 12 | observations marked as poor quality still included| high - compromises validity| apply qualitiy filter |
| Division by zero when no valid values exists | 26 | Then zero division error and no output generated | high - no execution possible | check if valid values is empty before dividing |
| Input file is not closed|
| hard coded input/output paths |
| no input validation or error handling | 


correctness defect:
The original code does not filter observations using the quality column. 
The original code counts non-zero NDVI values instead of counting all usable observations. 
float point error (0.499999)

engineering defect:
Missing input file resource management
Hard-coded file paths and missing error handling
Division by zero when no valid values exists
Input file is not closed
no functions / no structure
no check if results already stored - overwrite it
dataformat input not checked
not reusing previous calculated values

## Next steps

- Which issue would you address first, and why?
- Which change reorganizes the code without changing its calculation?
- What evidence would demonstrate that a later improvement works?
