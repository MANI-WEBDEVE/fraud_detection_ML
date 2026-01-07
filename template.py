import os
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='[%(asctime)s]: %(message)s')

project_name = "fraud_detection"

# Yeh list define karti hai ke humein kaunse folders aur files chahiye
list_of_files = [
    ".github/workflows/.gitkeep",  # CI/CD ke liye
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py", # Data Ingestion, Transformation yahan honge
    f"src/{project_name}/utils/__init__.py", # Helper functions
    f"src/{project_name}/config/__init__.py", # Configuration files
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py", # Training aur Prediction pipeline
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/constants/__init__.py",
    "config/config.yaml", # Model parameters yahan honge
    "dvc.yaml", # MLOps pipeline
    "params.yaml", # Training parameters
    "requirements.txt",
    "setup.py", # Project ko as a package install karne ke liye
    "research/trials.ipynb", # Jupyter notebooks experiment ke liye
    "templates/index.html" # Agar web app banani ho
]

for filepath in list_of_files:
    filepath = Path(filepath)
    filedir, filename = os.path.split(filepath)

    if filedir != "":
        os.makedirs(filedir, exist_ok=True)
        logging.info(f"Creating directory; {filedir} for the file: {filename}")

    if (not os.path.exists(filepath)) or (os.path.getsize(filepath) == 0):
        with open(filepath, "w") as f:
            pass
            logging.info(f"Creating empty file: {filepath}")
    else:
        logging.info(f"{filename} is already exists")