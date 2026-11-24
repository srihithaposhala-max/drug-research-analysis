
# Drug Detection and Medicine Information Research

## Project Description
A research project focused on evaluating
image-based medicine identification using
machine learning and image processing.

## Technologies
- Python 3.12
- OpenCV
- NumPy
- Pandas
- Scikit-learn
- Jupyter Notebook

## Project Structure
- data/raw: Original dataset
- data/interim: Intermediate data
- data/processed: Cleaned data
- notebooks: Research notebooks
- src: Python source code
- tests: Automated tests
- reports: Research reports

## Environment Setup
Create virtual environment:
python -m venv .venv

Activate environment:
.venv\Scripts\activate.bat

Install dependencies:
pip install -r requirements.txt

## Research Documents
- research_question.md
- preregistration.md
# Synthetic Image Classification Research

## Project Overview

This project implements a reproducible synthetic image-classification pipeline using Python and machine-learning techniques.

## Technologies Used

- Python 3.12
- NumPy
- Pandas
- OpenCV
- Pillow
- Scikit-learn
- Pytest
- Joblib

## Dataset

The project contains 30 synthetic images representing six visual categories.

## Algorithm

Support Vector Machine (SVM).

## Evaluation

Accuracy, precision, recall, F1-score and confusion matrix.

## How to Run

Activate the virtual environment and install dependencies:

```bash
python -m pip install -r requirements.txt
```

Generate the synthetic dataset:

```bash
python src/generate_dataset.py
```

Prepare the dataset:

```bash
python src/prepare_dataset.py
```

Preprocess the images:

```bash
python src/preprocess_dataset.py
```

Train the model:

```bash
python src/train_model.py
```

Evaluate the model:

```bash
python src/evaluate_model.py
```

Run automated tests:

```bash
python -m pytest -v
```

## Research Limitation

The project uses synthetic illustrations and does not identify real medicines or provide medical recommendations.