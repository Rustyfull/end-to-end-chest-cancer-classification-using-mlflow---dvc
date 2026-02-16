import  setuptools
from setuptools import find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()



__version__ = "0.0.0"

REPO_NAME = "Chest-Cancer-Classification-Project"
GITHUB_REPO_NAME = "end-to-end-chest-cancer-classification-using-mlflow---dvc"
AUTHOR_USER_NAME ="Rustyfull"
SRC_REPO = "cnnClassifier"
AUTHOR_EMAIL = "kanarusty2002@gmail.com"



setuptools.setup(
    name=SRC_REPO,
    version=__version__,
    author=AUTHOR_USER_NAME,
    author_email=AUTHOR_EMAIL,
    description="A small python package for CNN app",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url=f"https://github.com/{AUTHOR_USER_NAME}/{GITHUB_REPO_NAME}",
    project_urls={
        "Bug-Tracker": f"https://github.com/{AUTHOR_USER_NAME}/{GITHUB_REPO_NAME}/issues"
},
    package_dir={"":"src"},
    packages=setuptools.find_packages(where="src")

)
