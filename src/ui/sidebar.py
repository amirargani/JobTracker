# Sidebar control panel component including language toggle and cache reload.

import streamlit as st

def render_sidebar(df, last_update, t):
    """
    Render the sidebar UI containing language selection, data reload button,
    and cache-clearing operations.

    Parameters:
    ----------
    df : pd.DataFrame
        The dataset to reference (optional/not directly used in this view but passed for consistency).
    last_update : str
        Formatted timestamp of the last loaded data.
    t : dict
        Bilingual UI text dictionary for the active language.
    """
    with st.sidebar:
        # Language segmented control selector at the top of the sidebar
        selected_lang = st.segmented_control(
            "Language / Sprache",
            options=["DE", "EN"],
            default=st.session_state.language,
            label_visibility="collapsed"
        )
        # Fallback to English (EN) if selection is blank
        active_lang = selected_lang if selected_lang else "EN"
        
        # Trigger immediate app rerun to apply translation mappings on language switch
        if active_lang != st.session_state.language:
            st.session_state.language = active_lang
            st.rerun()
        
        st.header(t["sidebar_header"])
        st.markdown(f"**{t['last_update']}**  \n`{last_update}`")
        
        st.markdown(t["reload_desc"])
        
        # Clear cached data loads on manual reload button trigger
        if st.button(t["reload_btn"], width="stretch"):
            st.cache_data.clear()
            st.cache_resource.clear()
            st.rerun()
    return None

