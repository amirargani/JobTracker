# Filter controls UI component for slicing and dicing the dataset.

import streamlit as st

def render_filters(df, t):
    """
    Render multiselect filter controls for Response, Category, and Year.

    Parameters:
    ----------
    df : pd.DataFrame
        The full dataset containing available options.
    t : dict
        Bilingual UI text dictionary for the active language.

    Returns:
    -------
    tuple
        A tuple of lists containing selected values for (antwort, kategorien, selected_jahre_input).
    """
    st.markdown(t["filter_title"])
    
    # Organize controls into a 3-column layout
    col_left, col_mid, col_right = st.columns(3)
    
    with col_left:
        # Multiselect filter for application response status (e.g. Open, Rejection, Offer)
        antwort = st.multiselect(
            t["filter_response"],
            options=sorted(df["Response"].unique()),
            placeholder=t["placeholder_all"]
        )
    
    with col_mid:
        # Multiselect filter for job category mapping (e.g. AI Engineer, Data Scientist)
        kategorien = st.multiselect(
            t["filter_category"],
            options=sorted(df["Category"].unique()),
            placeholder=t["placeholder_all"]
        )
    
    with col_right:
        # Multiselect filter for calendar year (casts to integer for displaying clean values)
        available_years = sorted(df["Year"].dropna().unique())
        year_options = [int(y) for y in available_years]
        selected_jahre_input = st.multiselect(
            t["filter_year"],
            options=year_options,
            placeholder=t["placeholder_all"]
        )
        
    return antwort, kategorien, selected_jahre_input

