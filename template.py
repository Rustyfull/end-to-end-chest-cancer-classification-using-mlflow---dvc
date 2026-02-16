import os
import sys
from pathlib import Path
import  logging

log_dir = 'logs'
os.makedirs(log_dir)

log_file = os.path.join(log_dir,'running.logs')

logging.basicConfig(level=logging.INFO,format="[%(asctime)s]: %(levelname)s: %(module)s: %(message)s",handlers=[
    logging.FileHandler(log_file),
    logging.StreamHandler(sys.stdout)
])

project_name = f"cnnClassifier"


list_of_files = [
    ".github/workflows/.gitkeep",
    f"src/{project_name}/__init__.py",
    f"src/{project_name}/components/__init__.py",
    f"src/{project_name}/utils/__init__.py",
    f"src/{project_name}/config/__init__.py",
    f"src/{project_name}/config/configuration.py",
    f"src/{project_name}/pipeline/__init__.py",
    f"src/{project_name}/entity/__init__.py",
    f"src/{project_name}/constants/__init__.py",
    "config/config.yml",
    "dvc.yml",
    "requirements.txt",
    "setup.py",
    "research/trials.ipynb",
    "templates/index.html"

]


for path in list_of_files:
    path = Path(path)
    file_dir, file_name = os.path.split(path)

    if file_dir != "":
        os.makedirs(file_dir, exist_ok=True)
        logging.info(f"Creating directory: {file_dir} for the file {file_name}")


    if not (os.path.exists(path)) or (os.path.getsize(path) == 0):
        with open(path, "w") as f:
            pass
        logging.info(f"Creating empty file : {path}")

    else:
        logging.info(f"{file_name} is already exist")

