#pip install -e .
from pathlib import Path

from setuptools import find_packages, setup


ROOT_DIR = Path(__file__).parent
REQUIREMENTS_FILE = ROOT_DIR / "requirements.txt"

with REQUIREMENTS_FILE.open(encoding="utf-8") as requirements_file:
    requirements = [
        line.strip()
        for line in requirements_file
        if line.strip() and not line.lstrip().startswith("#")
    ]

setup(
    name="YT-SEO analysis",
    version="0.1.0",
    description="analysis YT SEO",
    packages=find_packages(),
    install_requires=requirements,
)