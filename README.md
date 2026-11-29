# Laptop Price Prediction

A Streamlit dashboard for estimating laptop prices (a regression problem).
This is the first version: predictions are **simulated** and no model is trained yet.

## Features
- Signup and login with input validation
- SQLite user database with bcrypt password hashing
- Home, Data Explorer and Price Prediction pages

## Dataset
The app is designed for the public Kaggle "Laptop Price" dataset by Muhammet Varli.
Download it and save it as `data/laptop_price.csv`.
Required columns: Company, TypeName, Inches, Ram, Memory, Price_euros.

`data/sample_laptop.csv` contains made-up rows for testing the interface. It is
used only when `data/laptop_price.csv` is missing.

## Installation (Windows PowerShell)
```powershell
python -m venv myvenv
.\myvenv\Scripts\Activate.ps1
pip install -r requirements.txt
```
If you already have a virtual environment, activate it instead of creating one.

## Run
```powershell
streamlit run app.py
```

## Project Structure
- `app.py`: entry point, login check and navigation
- `auth.py`: validation, password hashing and login
- `database.py`: SQLite functions
- `data_utils.py`: data loading and cleaning
- `predictor.py`: simulated prediction rules
- `views/`: dashboard screens

## Security
`users.db`, `.env`, secrets and virtual environments are listed in `.gitignore`.
The app needs no API keys or environment variables.
