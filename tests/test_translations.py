# Unit tests to validate translation dictionary integrity.

from src.ui.translations import TRANSLATIONS

def test_translations_keys_match():
    """
    Ensure the German (DE) and English (EN) translation dictionaries 
    have exactly the same set of keys to prevent runtime UI rendering crashes.
    """
    de_keys = set(TRANSLATIONS["DE"].keys())
    en_keys = set(TRANSLATIONS["EN"].keys())
    
    # Assert both sets of keys are identical
    assert de_keys == en_keys, f"Missing keys in DE: {en_keys - de_keys}. Missing keys in EN: {de_keys - en_keys}."

