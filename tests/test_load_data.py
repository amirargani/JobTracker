# Unit tests to validate data loading, column renaming, status standardization, and duration calculation.

import pandas as pd
import pytest
from unittest.mock import patch
import os
from src.data.data_loader import load_data

def test_load_data_success():
    """
    Test successful loading, cleaning, mapping, and calculations of data 
    by mocking environment variables and Excel response.
    Note: Always call load_data.__wrapped__() to bypass Streamlit cache decorators in unit tests.
    """
    # Mock dataframe simulating the exact schema returned by Google Sheets
    mock_df = pd.DataFrame({
        "Datum": ["01.08.2026", "02.08.2026", "03.08.2026"],
        "Firmenname": ["Company A", "Company B", "Company C"],
        "Position als": ["AI Engineer", "BI Engineer", "Other"],
        "Antwort": ["Offen", "Absage", "Zusage"],
        "Absagesdatum": [None, "10.08.2026", None],
        "Einladungsdatum": [None, None, "05.08.2026"],
    })
    
    # Patch getenv and read_excel calls to isolate mock testing
    with patch("src.data.data_loader.os.getenv") as mock_getenv, \
         patch("src.data.data_loader.pd.read_excel") as mock_read_excel:
        
        mock_getenv.return_value = "https://example.com/sheet"
        mock_read_excel.return_value = mock_df
        
        # Invoke the unwrapped function to bypass Streamlit cache decoration
        df, load_time = load_data.__wrapped__()
        
        # Verify that raw German column headers were successfully mapped to standard English
        assert "Date" in df.columns
        assert "Company Name" in df.columns
        assert "Position" in df.columns
        assert "Response" in df.columns
        assert "Rejection Date" in df.columns
        
        # Verify status standardization mapping
        # "Offen" -> "Open", "Absage" -> "Rejection", "Zusage" -> "Offer"
        assert df.loc[0, "Response"] == "Open"
        assert df.loc[1, "Response"] == "Rejection"
        assert df.loc[2, "Response"] == "Offer"
        
        # Verify application duration in days: Rejection Date - Date
        # 10.08.2026 - 02.08.2026 = 8 days
        assert df.loc[1, "Duration (Days)"] == 8
        assert pd.isna(df.loc[0, "Duration (Days)"])
        
        # Verify year extraction from Date
        assert df.loc[0, "Year"] == 2026
        
        # Verify role categorization rules mapping
        assert df.loc[0, "Category"] == "AI Engineer"
        assert df.loc[1, "Category"] == "Data Analyst" # BI Engineer maps to Data Analyst
        assert df.loc[2, "Category"] == "Sonstige"
        
        assert load_time is not None

def test_load_data_no_env_variable():
    """Verify load_data throws a ValueError when the Google Sheets environment variable is missing."""
    with patch("src.data.data_loader.os.getenv") as mock_getenv:
        mock_getenv.return_value = None
        with pytest.raises(ValueError, match="GOOGLE_SHEET_URL environment variable is not set in .env file"):
            load_data.__wrapped__()

