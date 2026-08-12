# Unit tests to validate position title classification and mapping logic.

from src.data.data_loader import map_position

def test_map_position_ai_engineer():
    """Verify mapping of AI and Machine Learning positions."""
    assert map_position("AI Engineer") == "AI Engineer"
    assert map_position("machine learning engineer") == "AI Engineer"
    assert map_position("ML Developer") == "AI Engineer"

def test_map_position_data_scientist():
    """Verify mapping of Data Scientist positions."""
    assert map_position("Data Scientist") == "Data Scientist"
    assert map_position("Junior Data Scientist") == "Data Scientist"

def test_map_position_data_engineer():
    """Verify mapping of Data Engineer and Analytics Engineer positions."""
    assert map_position("Data Engineer") == "Data Engineer"
    assert map_position("Analytics Engineer") == "Data Engineer"

def test_map_position_data_analyst():
    """Verify mapping of Data Analyst, BI, and CRM Analyst positions (including BI Engineer mapped to Data Analyst)."""
    assert map_position("Data Analyst") == "Data Analyst"
    assert map_position("BI Engineer") == "Data Analyst"
    assert map_position("CRM Analyst") == "Data Analyst"

def test_map_position_software_developer():
    """Verify mapping of general Software Developer and Engineer positions."""
    assert map_position("Software Developer") == "Software Developer"
    assert map_position("Cloud Developer") == "Software Developer"
    assert map_position("Java Entwickler") == "Software Developer"

def test_map_position_fullstack_developer():
    """Verify mapping of Fullstack Developer positions."""
    assert map_position("Fullstack Developer") == "Fullstack Developer"
    assert map_position("Full Stack Developer") == "Fullstack Developer"

def test_map_position_sonstige():
    """Verify fallback and special roles (e.g. Business Central or untracked categories)."""
    # Developer Business Central has its own category in the code
    assert map_position("Developer Business Central") == "Developer Business Central"
    assert map_position("Other Role") == "Sonstige"
    assert map_position(None) == "Sonstige"

def test_map_position_integration_engineer():
    """Verify mapping of Integration Engineer positions."""
    assert map_position("Integration Engineer") == "Integration Engineer"
    assert map_position("System Integration Specialist") == "Integration Engineer"
    assert map_position("Systemintegration") == "Integration Engineer"

def test_map_position_automation_manager():
    """Verify mapping of Automation Manager positions."""
    assert map_position("Automation Manager") == "Automation Manager"
    assert map_position("Junior Automation Manager") == "Automation Manager"

def test_map_position_backend_developer():
    """Verify mapping of Backend Developer positions."""
    assert map_position("Backend Developer") == "Backend Developer"
    assert map_position("Senior Backend Engineer") == "Backend Developer"


