import pandas as pd
import re
import ssl
import datetime
import time
import streamlit as st
import os
from dotenv import load_dotenv

# Load environment variables from .env
load_dotenv()

def map_position(position):
    """
    Categorize job application titles into defined fields using regular expressions.

    Parameters:
    ----------
    position : str or float/NaN
        The job title to classify.

    Returns:
    -------
    str
        The mapped role category (e.g., 'Data Scientist', 'Data Analyst', etc.).
    """
    if pd.isna(position):
        return "Sonstige"

    p = str(position).lower().strip()
    # Normalize soft-hyphens, dashes, slashes
    p = p.replace("\xad", "").replace("–", "-").replace("—", "-").replace("/", " ")
    p = re.sub(r"\s+", " ", p)

    # AI Engineer
    if re.search(r"ai\s*(engineer|developer)|machine learning|\bml\b\s*(engineer|developer)?", p):
        return "AI Engineer"

    # Data Scientist
    if re.search(r"data scientist|scientist", p):
        return "Data Scientist"

    # Data Engineer
    if re.search(r"data engineer|analytics engineer|etl|datenverarbeitung", p):
        return "Data Engineer"

    # Data Analyst
    if re.search(r"data analyst|datenanalyst|data-analyst|data analytics|business analyst|operations analyst|crm analyst|crm data analyst|business data analyst|bi analyst|bi engineer|bi-spezialist|bi spezialist", p):
        return "Data Analyst"

    # Integration Engineer
    if re.search(r"integration engineer|systemintegration|system integration", p):
        return "Integration Engineer"

    # Automation Manager
    if re.search(r"automation manager", p):
        return "Automation Manager"

    # Developer Business Central
    if re.search(r"business central", p):
        return "Developer Business Central"

    # Fullstack Developer
    if re.search(r"full[\s-]?stack|fullstack", p):
        return "Fullstack Developer"

    # Backend Developer
    if re.search(r"backend", p):
        return "Backend Developer"

    # Software Developer
    if re.search(r"softwareentwickler|software developer|software engineer|cloud developer|developer|entwickler|c#|java|\.net", p):
        return "Software Developer"

    return "Sonstige"


@st.cache_data(ttl=60)
def load_data():
    """
    Fetch the job application dataset from the Google Sheet Excel export.

    Loads the URL from the GOOGLE_SHEET_URL environment variable, cleans response values,
    extracts the calendar year, and performs role categorization.

    Returns:
    -------
    tuple
        A tuple containing:
        - df (pd.DataFrame): The cleaned and processed DataFrame.
        - last_update (str): Formatted string of the last load timestamp.
    """
    # Bypass SSL certification check for macOS loads
    ssl._create_default_https_context = ssl._create_unverified_context
    sheet_url = os.getenv("GOOGLE_SHEET_URL")
    if not sheet_url:
        raise ValueError("GOOGLE_SHEET_URL environment variable is not set in .env file")
    url = f"{sheet_url}&cache_bust={time.time()}"
    df = pd.read_excel(url)
    df.columns = df.columns.str.strip()

    # Dynamic column mapping to map German/English headers to English internally
    rename_dict = {
        "Datum": "Date",
        "date": "Date",
        "Firmenname": "Company Name",
        "company name": "Company Name",
        "Company": "Company Name",
        "company": "Company Name",
        "Position als": "Position",
        "position": "Position",
        "Position": "Position",
        "Antwort": "Response",
        "response": "Response",
        "Response": "Response",
        "Status": "Response",
        "status": "Response",
        "Absagesdatum": "Rejection Date",
        "rejection date": "Rejection Date",
        "Rejection Date": "Rejection Date",
        "Einladungsdatum": "Invitation Date",
        "invitation date": "Invitation Date",
        "Invitation Date": "Invitation Date"
    }
    df = df.rename(columns=rename_dict)

    # Standardize status values in case they are entered in German
    if "Response" in df.columns:
        df["Response"] = df["Response"].replace({
            "Offen": "Open",
            "offen": "Open",
            "Absage": "Rejection",
            "absage": "Rejection",
            "Zusage": "Offer",
            "zusage": "Offer"
        })

    # 1. Clean response column (fill empty values with 'Open')
    if "Response" in df.columns:
        df["Response"] = df["Response"].fillna("Open").str.strip()

    # 2. Convert datetimes and extract the year
    for col in ["Date", "Rejection Date"]:
        if col in df.columns:
            df[col] = pd.to_datetime(df[col], dayfirst=True, errors="coerce")
    if "Date" in df.columns:
        df["Year"] = df["Date"].dt.year.astype("Int64")
    
    # Calculate application duration in days on load
    if "Date" in df.columns and "Rejection Date" in df.columns:
        df["Duration (Days)"] = (df["Rejection Date"] - df["Date"]).dt.days

    # 3. Categorize positions using map_position regex
    if "Position" in df.columns:
        df["Category"] = df["Position"].apply(map_position)

    load_time = datetime.datetime.now().strftime("%d.%m.%Y %H:%M:%S")
    return df, load_time
