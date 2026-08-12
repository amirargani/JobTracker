# Bewerbungsübersicht

[![License](https://img.shields.io/badge/License-Apache_2.0-D22128?style=for-the-badge&logo=apache)](../LICENSE.txt)
[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?style=for-the-badge&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.34%2B-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io/)
[![Plotly](https://img.shields.io/badge/Plotly-Charts-3F4F75?style=for-the-badge&logo=plotly&logoColor=white)](https://plotly.com/)

🇺🇸 [English Version](../README.md)

Ein interaktives, erstklassiges Dashboard, das mit **Streamlit** erstellt wurde, um Job-Bewerbungen zu verfolgen, zu analysieren und zu visualisieren. Die Anwendung lädt dynamisch Live-Daten aus Google Sheets, gruppiert die Stellen in Kategorien und berechnet Antwortstatistiken.

---

## Inhaltsverzeichnis

- [Projektübersicht](#projektübersicht)
- [Installation & Einrichtung](#installation--einrichtung)
- [Ausführung](#ausführung)
- [Projektstruktur](#projektstruktur)
- [Daten-Pipeline & Kategorisierung](#daten-pipeline--kategorisierung)
- [UI-Komponenten](#ui-komponenten)
- [Changelog](#changelog)

---

## Projektübersicht

Diese Anwendung dient als Echtzeit-Dashboard zur Verfolgung des Fortschritts von aktiven und historischen Bewerbungen. Sie verbindet sich mit einem Google-Sheets-Dokument, verarbeitet Daten und Kategorien und bietet visuelle Analysen zu Antwortzeiten, Kategorien und zeitlichen Verläufen.

| | |
|---|---|
| **Datenquelle** | Google Sheets Excel-Export (`HIER_DEINE_TABELLEN_ID_EINTRAGEN`) |
| **Caching** | `st.cache_data` mit einer Gültigkeit (TTL) von 60 Sekunden |
| **Design-Theme** | Dark Mode (konfigurierbar in `.streamlit/config.toml`) |
| **Haupt-Frameworks** | Streamlit + Plotly Express |

---

## Installation & Einrichtung

1. Installieren Sie die erforderlichen Python-Pakete auf Ihrem System:

```bash
pip3 install streamlit plotly pandas openpyxl python-dotenv
```

2. Richten Sie Ihre Umgebungsvariablen ein:
   Kopieren Sie die Beispiel-Umgebungsdatei nach `.env` und tragen Sie Ihre tatsächliche Google-Sheet-Export-URL ein:
```bash
cp .env.example .env
```

---

## Ausführung

Um die Streamlit-Anwendung lokal zu starten, führen Sie folgenden Befehl im Projekt-Wurzelverzeichnis aus:

```bash
streamlit run app.py
```

Falls `streamlit` nicht direkt in Ihrer System-Variable `PATH` hinterlegt ist, starten Sie es alternativ über Python:

```bash
python3 -m streamlit run app.py
```

Standardmäßig startet die Anwendung im Browser unter `http://localhost:8501`.

### Tests ausführen

Führen Sie folgenden Befehl aus, um die automatisierten Unit-Tests zu starten:

```bash
python3 -m pytest tests/
```

---

## Projektstruktur

```text
Bewerbung/
├── .streamlit/
│   └── config.toml                         # Theme-Konfiguration (Dark Mode)
├── .agents/
│   ├── AGENTS.md                           # Richtlinien und Regeln des Workspaces
│   └── skills/
│       └── developing-with-streamlit       # Symlink zum Streamlit-Entwicklungsskill
├── docs/
│   └── DE.md                               # Projekt-Dokumentation (German)
├── src/
│   ├── data/
│   │   ├── __init__.py
│   │   └── data_loader.py                  # Live-Google-Sheets-Abfrage & Job-Kategorisierung
│   └── ui/
│       ├── __init__.py
│       ├── charts.py                       # Pivot-Tabellen, Verteilungen und Balkendiagramme
│       ├── details_table.py                # Interaktive Haupt-Datentabelle
│       ├── filters.py                      # Multi-Select-Filter (Status, Kategorie, Jahr)
│       ├── kpis.py                         # Metriken (Bewerbungen, Firmen, Absagen, Offen)
│       ├── sidebar.py                      # Steuerungs-Sidebar mit manuellem Reload & Cache-Leerung
│       └── translations.py                 # Englisch/Deutsches UI-Wörterbuch
├── tests/
│   ├── __init__.py
│   ├── test_data_loader.py                 # Tests für die Zuweisung der Position-Kategorien
│   ├── test_load_data.py                   # Mock-Tests für den Live-Excel-Datenimport
│   └── test_translations.py                # Symmetrie-Tests für Übersetzungen (Deutsch/Englisch)
├── .env.example                            # Vorlage für Umgebungsvariablen
├── .gitattributes                          # Git Zeilenenden-Standardisierung (LF)
├── .gitignore                              # Git Ignore-Regeln (ignoriert .env, Caches etc.)
├── app.py                                  # Haupteinstiegspunkt der Streamlit-Anwendung
├── README.md                               # Projekt-Dokumentation (Englisch)
├── requirements.txt                        # Liste der Projekt-Abhängigkeiten
└── setup.py                                # Packaging- und Setup-Konfigurationsdatei
```


## Daten-Pipeline & Kategorisierung

### Google Sheets / Excel Schema
Die Eingabetabelle (Google Sheet oder Excel-Datei) muss folgende Spalten enthalten:
- **`Datum`**: Das Datum der Bewerbung (z. B. `TT.MM.JJJJ`).
- **`Firmenname`**: Name des Unternehmens.
- **`Position als`**: Die Berufsbezeichnung (wird für die automatische Kategorisierung verwendet).
- **`Antwort`**: Der Antwortstatus (z. B. `"Offen"`, `"Absage"`, `"Zusage"`; leere Werte werden standardmäßig als `"Offen"` gewertet).
- **`Absagesdatum`**: Das Datum der Absage (wird zur Berechnung der Antwortzeit verwendet).
- **`Einladungsdatum`**: Das Datum der Einladung zum Vorstellungsgespräch.
- **`Link`**: URL der Stellenausschreibung.
- **`Link.1`**: Zusätzliche Notizen oder sekundäre Links.

### Verarbeitungsschritte
1. **Google Sheets Download**: Das Hilfsprogramm `load_data` lädt den dynamischen Excel-Export aus Google Sheets über einen SSL-unverifizierten Kontext (optimiert für macOS-Kompatibilität).
2. **Datenbereinigung**: Leere Felder in der Spalte **Antwort** werden standardmäßig mit `"Offen"` belegt. Das jeweilige Bewerbungsjahr wird aus dem Bewerbungsdatum extrahiert.
3. **Bewerbungsdauer**: Berechnet die vergangene Zeit (in Tagen) zwischen dem Bewerbungsdatum (`Datum`) und dem Absagedatum (`Absagesdatum`).
4. **Klassifizierung**: Bewerbungen werden anhand von regulären Ausdrücken (Regex) in folgende Fachbereiche eingeteilt:
    - **AI Engineer**
    - **Data Scientist**
    - **Data Engineer**
    - **Data Analyst**
    - **Software Developer**
    - **Fullstack Developer**
    - **Backend Developer**
    - **Developer Business Central**
    - **Integration Engineer**
    - **Automation Manager**
    - **Sonstige**

---

## UI-Komponenten

- **Sprachauswahl**: Ein Schalter (über `st.segmented_control`) in der Sidebar, um die gesamte Dashboard-Benutzeroberfläche, Beschriftungen und Diagrammtexte zwischen Deutsch und Englisch umzuschalten.
- **Steuerungs-Sidebar**: Zeigt den Zeitstempel des letzten Daten-Updates an und bietet einen Button zum manuellen Leeren des Caches (`st.cache_data.clear()`).
- **Filter-Zeile**: Horizontale Multi-Select-Filter zur schnellen Filterung der Daten nach Antwortstatus, Kategorie und Kalenderjahr.
- **KPI-Metriken**: Echtzeit-Zusammenfassung mit der Anzahl der Gesamtbewerbungen, der eindeutigen Firmen, der eindeutigen Kategorien sowie der Anzahl an Absagen und offenen Bewerbungen.
- **Pivot-Tabelle & Kuchendiagramm**: Eine vergleichende Pivot-Tabelle, welche die Rückmeldungen über alle Fachbereiche hinweg aufschlüsselt, kombiniert mit einer visuellen Verteilung der Kategorien als Kuchendiagramm.
- **Absage-Details**: Balkendiagramme zur Darstellung der Absagen nach Kategorie und Jahr, sowie eine detaillierte Analyse der Antwortdauer (Durchschnitt, Median, Min, Max Tage bis zur Absage).
- **Trends & Verläufe**: Zeitlicher Verlauf der Bewerbungseingänge pro Monat sowie der durchschnittlichen Antwortzeit bis zur Absage.
- **Interaktive Details-Tabelle**: Eine interaktive Datenansicht mit ausblendbaren internen Spalten zur detaillierten Tabelleninspektion.

---

## Changelog

### v1.0
- **Flexible Spaltenzuordnung**: Integration einer dynamischen Spaltenzuordnung zur Unterstützung sowohl deutscher (`Datum`, `Firmenname` etc.) als auch englischer (`Date`, `Company Name` etc.) Spaltenköpfe in der Quelltabelle, einschließlich automatischer Standardisierung englischer Statuswerte (`"Open"`, `"Rejection"`, `"Offer"`).
- **Automatisierte Testumgebung**: Hinzufügen einer lokalen `pytest`-Testumgebung zur Validierung der Rollenkategorisierung (abdeckend für alle Hauptkategorien inklusive `Integration Engineer`, `Automation Manager` und `Backend Developer`), Überprüfung der Übersetzungssymmetrie zwischen Deutsch und Englisch sowie Mock-Tests für den Live-Excel-Datenimport.
- **Git- und Umgebungskonfiguration**: `.gitignore` hinzugefügt, um das Tracking von virtuellen Umgebungen, Python-Caches und `.env`-Dateien zu verhindern. `.gitattributes` zur Durchsetzung von standardmäßigen LF-Zeilenenden und `.env.example` als Vorlage erstellt.
- **Zweisprachige Benutzeroberfläche**: Implementierung einer vollständigen Sprachumschaltung (über `st.segmented_control`) zwischen Deutsch und Englisch, die alle UI-Elemente, KPIs, Pivot-Tabellen, Diagrammachsen/-legenden und Tabellenwerte dynamisch übersetzt. Standardmäßig auf Englisch (EN) eingestellt und im `localStorage` des Browsers über Seiten-Refreshes hinweg gespeichert.
- **Live-Google-Sheets-Sync**: Dynamischer Spreadsheet-Download und automatische Cache-Aktualisierung implementiert.
- **Interaktive Visualisierungen**: Filter-integrierte Plotly-Linien-, Balken- und Kuchendiagramme erstellt.
- **Antwortdauer-Metriken**: Durchschnitts- und Median-Berechnungen für die Absagedauer integriert.
- **Custom MutationObserver**: Einbindung einer eigenen HTML/JS-Komponente (`st.components.v2`), um die standardmäßige englische Beschriftung `"Select all"` der Steuerelemente in `"Alle"` zu übersetzen.
- **Symlink-Auflösung**: Fehlerbehebung für den lokalen Streamlit-Entwicklungsskill im Ordner `.agents/skills`.
- **Rollen-Korrektur**: Zuweisung der Position `"BI Engineer"` unter die Kategorie **Data Analyst** in die Regulären Ausdrücke integriert.
