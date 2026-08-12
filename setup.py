# Setup configuration for the Bewerbung Dashboard package.
# Allows local installation in development mode: pip install -e .

from setuptools import setup, find_packages

setup(
    name='bewerbung_dashboard',
    version='0.1.0',
    description='Bewerbung Dashboard built with Streamlit.',
    author='Amir Argani',
    # Automatically discover code packages inside src/
    packages=find_packages(),
    # Define project runtime dependencies
    install_requires=[
        'streamlit>=1.34.0',
        'plotly>=5.0.0',
        'pandas>=2.0.0',
        'openpyxl>=3.0.0',
        'python-dotenv>=1.0.0',
    ]
)

