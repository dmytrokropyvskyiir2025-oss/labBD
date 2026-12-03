from setuptools import find_packages, setup

setup(
    name="airbnb-flask-backend",
    version="1.0.0",
    description="Back-End (Flask + MySQL) для бази даних Airbnb",
    packages=find_packages(exclude=("tests",)),
    install_requires=[
        "Flask>=3.0",
        "Flask-SQLAlchemy>=3.1",
        "PyMySQL>=1.1",
        "cryptography>=42.0",
        "PyYAML>=6.0",
    ],
    python_requires=">=3.9",
)
