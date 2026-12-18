<<<<<<< HEAD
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

Measurement rules

An observation is considered usable when all of the following conditions are met:

Quality code equals 0.
Red and NIR reflectance values are finite.
Both reflectance values are within the interval [0, 1].
The sum of Red and NIR is greater than zero.

Quality code 1 indicates an excluded observation. Unknown quality codes raise a ValueError.

The NDVI is calculated using:

NDVI=NIR−RedNIR+Red

The resulting NDVI value is within the range [-1, 1] for valid observations.

Invalid or excluded observations return NaN.

Summary report

The summarize() function:

Counts all input observations (n_total).
Counts finite, usable NDVI values (n_valid).
Calculates the arithmetic mean of valid NDVI values (mean_ndvi).

Invalid values (NaN) are excluded from the mean calculation.

If no valid observations are available, the mean is None and the CLI rejects the report request with status code 2.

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


# Package verification

The project can be built and verified using:

powershell
uv run --locked python scripts/check_project.py --deliver


This command performs:

Ruff lint checks.
Ruff formatting checks.
Automated tests with coverage.
API documentation generation.
Package building.
Installation and verification of the built wheel in an isolated environment.

A successful delivery check ends with:
CHECKS PASSED; installed wheel verified

The installed package is tested independently of the source directory.

The generated verification report is saved as:
reports/wheel.json
=======
# fieldcheck-work-test



## Getting started

To make it easy for you to get started with GitLab, here's a list of recommended next steps.

Already a pro? Just edit this README.md and make it your own. Want to make it easy? [Use the template at the bottom](#editing-this-readme)!

## Add your files

* [Create](https://docs.gitlab.com/user/project/repository/web_editor/#create-a-file) or [upload](https://docs.gitlab.com/user/project/repository/web_editor/#upload-a-file) files
* [Add files using the command line](https://docs.gitlab.com/topics/git/add_files/#add-files-to-a-git-repository) or push an existing Git repository with the following command:

```
cd existing_repo
git remote add origin https://gitlab.dlr.de/hopp_hn/fieldcheck-work-test.git
git branch -M main
git push -uf origin main
```

## Integrate with your tools

* [Set up project integrations](https://gitlab.dlr.de/hopp_hn/fieldcheck-work-test/-/settings/integrations)

## Collaborate with your team

* [Invite team members and collaborators](https://docs.gitlab.com/user/project/members/)
* [Create a new merge request](https://docs.gitlab.com/user/project/merge_requests/creating_merge_requests/)
* [Automatically close issues from merge requests](https://docs.gitlab.com/user/project/issues/managing_issues/#closing-issues-automatically)
* [Enable merge request approvals](https://docs.gitlab.com/user/project/merge_requests/approvals/)
* [Set auto-merge](https://docs.gitlab.com/user/project/merge_requests/auto_merge/)

## Test and Deploy

Use the built-in continuous integration in GitLab.

* [Get started with GitLab CI/CD](https://docs.gitlab.com/ci/quick_start/)
* [Analyze your code for known vulnerabilities with Static Application Security Testing (SAST)](https://docs.gitlab.com/user/application_security/sast/)
* [Deploy to Kubernetes, Amazon EC2, or Amazon ECS using Auto Deploy](https://docs.gitlab.com/topics/autodevops/requirements/)
* [Use pull-based deployments for improved Kubernetes management](https://docs.gitlab.com/user/clusters/agent/)
* [Set up protected environments](https://docs.gitlab.com/ci/environments/protected_environments/)

***

# Editing this README

When you're ready to make this README your own, just edit this file and use the handy template below (or feel free to structure it however you want - this is just a starting point!). Thanks to [makeareadme.com](https://www.makeareadme.com/) for this template.

## Suggestions for a good README

Every project is different, so consider which of these sections apply to yours. The sections used in the template are suggestions for most open source projects. Also keep in mind that while a README can be too long and detailed, too long is better than too short. If you think your README is too long, consider utilizing another form of documentation rather than cutting out information.

## Name
Choose a self-explaining name for your project.

## Description
Let people know what your project can do specifically. Provide context and add a link to any reference visitors might be unfamiliar with. A list of Features or a Background subsection can also be added here. If there are alternatives to your project, this is a good place to list differentiating factors.

## Badges
On some READMEs, you may see small images that convey metadata, such as whether or not all the tests are passing for the project. You can use Shields to add some to your README. Many services also have instructions for adding a badge.

## Visuals
Depending on what you are making, it can be a good idea to include screenshots or even a video (you'll frequently see GIFs rather than actual videos). Tools like ttygif can help, but check out Asciinema for a more sophisticated method.

## Installation
Within a particular ecosystem, there may be a common way of installing things, such as using Yarn, NuGet, or Homebrew. However, consider the possibility that whoever is reading your README is a novice and would like more guidance. Listing specific steps helps remove ambiguity and gets people to using your project as quickly as possible. If it only runs in a specific context like a particular programming language version or operating system or has dependencies that have to be installed manually, also add a Requirements subsection.

## Usage
Use examples liberally, and show the expected output if you can. It's helpful to have inline the smallest example of usage that you can demonstrate, while providing links to more sophisticated examples if they are too long to reasonably include in the README.

## Support
Tell people where they can go to for help. It can be any combination of an issue tracker, a chat room, an email address, etc.

## Roadmap
If you have ideas for releases in the future, it is a good idea to list them in the README.

## Contributing
State if you are open to contributions and what your requirements are for accepting them.

For people who want to make changes to your project, it's helpful to have some documentation on how to get started. Perhaps there is a script that they should run or some environment variables that they need to set. Make these steps explicit. These instructions could also be useful to your future self.

You can also document commands to lint the code or run tests. These steps help to ensure high code quality and reduce the likelihood that the changes inadvertently break something. Having instructions for running tests is especially helpful if it requires external setup, such as starting a Selenium server for testing in a browser.

## Authors and acknowledgment
Show your appreciation to those who have contributed to the project.

## License
For open source projects, say how it is licensed.

## Project status
If you have run out of energy or time for your project, put a note at the top of the README saying that development has slowed down or stopped completely. Someone may choose to fork your project or volunteer to step in as a maintainer or owner, allowing your project to keep going. You can also make an explicit request for maintainers.
>>>>>>> 73462439e2e8158dac22f7a4e193ebb1397c6bc4
