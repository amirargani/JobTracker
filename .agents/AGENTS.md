# JobTracker - Workspace Rules

This file documents the workspace rules and guardrails for developers and AI agents working on the JobTracker project.

---

## Coding & Classification Guidelines

- **Role Categorization:** In `src/data/data_loader.py` (`map_position`), keep the classification patterns updated.
  - Position titles containing `"BI Engineer"` must be mapped to the `"Data Analyst"` category (as agreed with the user).
  - Regular expressions should remain clean, case-insensitive, and normalized.
- **Environment Configuration:** The Google Sheet URL must not be hardcoded in the source code. It must always be loaded dynamically from the environment via the `GOOGLE_SHEET_URL` variable using `python-dotenv`.
- **Git Commit Protection:** Never commit the `.env` file containing the live Google Sheet URL to the repository. The `.env` file must remain ignored by Git via the `.gitignore` configuration.
- **Markdown Code Blocks:** To ensure consistent layout rendering across different markdown parsers, avoid indenting nested code blocks inside list items. Always align code blocks to the left margin (no leading spaces).

---

## Localization & Internationalization (i18n)

- **Bilingual Support (DE / EN):** All user-facing strings (labels, tooltips, chart titles, table headers, KPI labels) must use `get_text(key, lang)` from `src/ui/translations.py`. Do not hardcode German or English strings directly in UI components.
- **Dictionary Synchronization:** Whenever a new translation key is added to `TRANSLATIONS` in `src/ui/translations.py`, ensure it is defined in both the `"DE"` and `"EN"` dictionaries.

---

## Architecture & Modular UI Structure

- **Separation of Concerns:**
  - `src/data/`: Data loading, Excel export parsing, pre-processing, date calculations, and role mapping.
  - `src/ui/`: Modular UI components (`sidebar.py`, `filters.py`, `kpis.py`, `charts.py`, `details_table.py`, `translations.py`).
  - `app.py`: Top-level application coordinator managing session state, layout rendering, and pipeline orchestration.
- **Component Design:** Keep UI components modular and reusable. Complex chart visualizations or data views should reside in their respective modules under `src/ui/`.

---

## Testing & Quality Assurance

- **Running Tests:** Always verify changes by running `pytest` from the project root.
- **Testing Cached Streamlit Functions:** When writing unit tests for functions decorated with Streamlit caching decorators (e.g. `@st.cache_data` or `@st.cache_resource`), always bypass the cache in test assertions by calling `func.__wrapped__()` instead of `func()` to avoid test interference from cached values.
- **Test Coverage:** When adding or updating role categorization rules or UI translations, ensure corresponding test cases in `tests/` (`test_data_loader.py`, `test_load_data.py`, `test_translations.py`) are updated or added.

---

## Workspace Skills & Streamlit Guidelines

- **Streamlit Development Skill:** The workspace contains the local skill `developing-with-streamlit` under `.agents/skills/developing-with-streamlit/`. AI agents and developers should consult it for UI styling, modern layout best practices, custom components (`st.components.v2`), and caching patterns.

