# 📝 Backend Engineer Assignment

## Overview

This repository contains a **backend scheduler assignment** with a `main.py` which you can run to test the final submission

All code is in Python and uses the shared utilities in `shared.py`.

---

## Requirements

- Python 3.13+
- Install dependencies
- It is recommended to use anaconda for ensuring that the python virtual environment installed is the right version

Use the following command after installing anaconda or miniconda to install your virtual environment to the right location with the right version:

```
conda create --prefix ./venv python=3.13
```

Use the following command for activating your environment when in the right directory:

```
conda activate ./venv
```

To install the dependency libraries, use the following command while the environment is active:

```
pip install -r requirements.txt
```

## File Structure

```
backend_engineer_assignment/
├─ main.py # Main scheduler script
├─ shared.py # Provided shared utilities
├─ test.py # Tests for logic
├─ requirements.txt # Python dependencies
└─ README.md # This file
```

## Running main.py

```
python main.py
```

## Running Tests

```
pytest -v test.py
```
