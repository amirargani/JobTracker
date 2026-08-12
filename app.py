# Installation: pip3 install streamlit plotly pandas openpyxl
# Run: streamlit run app.py
# Trigger reload: force watch update 1
import streamlit as st
import pandas as pd

# Load sub-modules from src/data and src/ml
from src.data import load_data

# Load UI components from src/ui
from src.ui import (
    render_sidebar,
    render_filters,
    render_kpi_cards,
    render_pivot_and_pie,
    render_rejections_by_category,
    render_rejection_duration,
    render_timelines,
    render_details_table
)

# Initialize language and hydration flag in session state (EN as default)
if "language" not in st.session_state or not st.session_state.language:
    st.session_state.language = "EN"
if "language_hydrated" not in st.session_state:
    st.session_state.language_hydrated = False

from src.ui.translations import TRANSLATIONS
current_lang = st.session_state.language if st.session_state.language in TRANSLATIONS else "EN"
t = TRANSLATIONS[current_lang]

st.set_page_config(
    page_title=t["page_title"],
    page_icon="📊",
    layout="wide"
)

# Custom CSS to adjust mouse pointer and prevent greying out (opacity: 0.5) during reruns
st.markdown(
    """
    <style>
    .legend .traces, .legendtoggle, .legendtext {
        cursor: default !important;
    }
    /* Prevents the elements from greying out (opacity: 0.5) during script execution or reruns */
    [data-stale="true"] {
        opacity: 1 !important;
    }
    </style>
    """,
    unsafe_allow_html=True
)

# Custom Component v2 to rename the native English "Select all" multiselect label to "Alle" (or keep as is in EN)
# and sync/persist selected language in browser's localStorage
_SELECT_ALL_RENAMER = st.components.v2.component(
    "select_all_renamer",
    html="<div style='display:none;'></div>",
    js="""
export default function (component) {
    const { data, setStateValue } = component;
    
    // 1. Read language from localStorage on initial load
    if (data.hydrate) {
        const storedLanguage = localStorage.getItem("streamlit_language");
        if (storedLanguage) {
            setStateValue("language", storedLanguage);
        } else {
            setStateValue("language", data.language);
        }
    } else {
        // 2. Save current language from Python to localStorage
        if (data.language) {
            localStorage.setItem("streamlit_language", data.language);
        }
    }

    console.log("CCv2 Renamer loaded!");
    if (!window.parent.selectAllObserver) {
        console.log("Setting up MutationObserver in main window...");
        window.parent.selectAllObserver = new MutationObserver(() => {
            const items = window.parent.document.querySelectorAll('li[role="option"]');
            items.forEach(item => {
                function renameText(node) {
                    if (node.nodeType === Node.TEXT_NODE) {
                        if (node.nodeValue.trim().toLowerCase() === 'select all') {
                            node.nodeValue = data.placeholder_all;
                        }
                    } else {
                        for (let child of node.childNodes) {
                            renameText(child);
                        }
                    }
                }
                renameText(item);
            });
        });
        window.parent.selectAllObserver.observe(window.parent.document.body, { childList: true, subtree: true });
    }
}
"""
)

# Run component to start translation and sync language with localStorage
component_state = _SELECT_ALL_RENAMER(
    key="renamer",
    data={
        "language": st.session_state.language,
        "placeholder_all": t["placeholder_all"],
        "hydrate": not st.session_state.language_hydrated
    }
)

# Hydrate language selection from localStorage back to Python
if not st.session_state.language_hydrated and component_state and "language" in component_state:
    new_lang = component_state["language"]
    st.session_state.language_hydrated = True
    if new_lang != st.session_state.language:
        st.session_state.language = new_lang
        st.rerun()


# 1. Load data from Google Sheets
df, last_update = load_data()

# 2. Translate DataFrame display values if language is German
df_display = df.copy()
if st.session_state.language == "DE":
    df_display["Response"] = df_display["Response"].replace({
        "Open": "Offen",
        "Rejection": "Absage",
        "Offer": "Zusage"
    })
    df_display["Category"] = df_display["Category"].replace({
        "Other": "Sonstige"
    })

# 3. Render sidebar controls (which includes language selector)
render_sidebar(df_display, last_update, t)

# Render main page filter controls
antwort, kategorien, selected_jahre_input = render_filters(df_display, t)

# 4. Filter dataset based on selected values
filtered_antworten = antwort if antwort else df_display["Response"].unique()
filtered_kategorien = kategorien if kategorien else df_display["Category"].unique()
filtered_jahre = selected_jahre_input if selected_jahre_input else df_display["Year"].dropna().unique()

# Include rows with NaN year when no year filter is active;
# exclude them only when a specific year is explicitly selected.
jahr_mask = df_display["Year"].isin(filtered_jahre)
if not selected_jahre_input:
    jahr_mask = jahr_mask | df_display["Year"].isna()

filtered = df_display[
    df_display["Category"].isin(filtered_kategorien) &
    df_display["Response"].isin(filtered_antworten) &
    jahr_mask
]

# Main Dashboard Title
st.title(t["main_title"])

# 5. Render KPI metrics row
render_kpi_cards(filtered, t)

# 6. Render Pivot table and Pie chart
render_pivot_and_pie(filtered, t)

# 7. Render rejections by category chart
render_rejections_by_category(filtered, t)

# 8. Render rejection duration analysis
render_rejection_duration(filtered, t)

# 9. Render timelines and trends charts
render_timelines(filtered, t)

# 10. Render detailed interactive Bewerbungs-Details data table
render_details_table(filtered, t)