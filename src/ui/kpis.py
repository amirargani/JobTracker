# KPI Metrics Cards UI component displaying quick overview counters.

import streamlit as st

def render_kpi_cards(filtered, t):
    """
    Render 5 KPI metric cards for total applications, unique companies,
    categories, rejections, and open applications.

    Parameters:
    ----------
    filtered : pd.DataFrame
        The filtered dataset to compute metrics from.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    c1, c2, c3, c4, c5 = st.columns(5)
    
    # Basic counts from the filtered DataFrame
    c1.metric(t["kpi_applications"], len(filtered), border=True)
    c2.metric(t["kpi_companies"], filtered["Company Name"].nunique(), border=True)
    c3.metric(t["kpi_categories"], filtered["Category"].nunique(), border=True)
    
    # Count rejections and open applications dynamically based on active language dictionary mappings
    absagen_count = len(filtered[filtered["Response"].str.lower() == t["val_rejection"].lower()])
    offen_count = len(filtered[filtered["Response"].str.lower() == t["val_open"].lower()])
    
    c4.metric(t["kpi_rejections"], absagen_count, border=True)
    c5.metric(t["kpi_open"], offen_count, border=True)

