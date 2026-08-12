# Interactive data table UI component for listing application records.

import streamlit as st

def render_details_table(filtered, t):
    """
    Render an interactive data table displaying the filtered application records.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered application records dataset.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    st.subheader(t["details_title"])
    
    # Define dynamic duration unit suffix based on active language setting
    duration_suffix = " Tage" if st.session_state.language == "DE" else " Days"
    
    # Configure and render interactive Streamlit DataFrame component
    st.dataframe(
        filtered,
        column_config={
            "Date": st.column_config.DateColumn(t["col_date"], format="DD.MM.YYYY"),
            "Company Name": st.column_config.TextColumn(t["col_company"]),
            "Position": st.column_config.TextColumn(t["col_position"]),
            "Category": st.column_config.TextColumn(t["col_category"]),
            "Response": st.column_config.TextColumn(t["col_response"]),
            "Rejection Date": st.column_config.DateColumn(t["col_rejection_date"], format="DD.MM.YYYY"),
            "Duration (Days)": st.column_config.NumberColumn(t["col_duration"], format=f"%d{duration_suffix}"),
            "Invitation Date": None, # Hide internal link/invitation columns
            "Link": None,
            "Link.1": None,
            "Link2": None,
            "Year": None  # Hide internal year column
        },
        hide_index=True,
        height=600
    )

