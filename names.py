"""this file contains the program to standardize names for ease of lookup and consistency across different
platforms and programs (sleeper, nba api, etc)"""
import unicodedata


def normalize_name(name):
    """Return a name in a comparable form: lowercase, no accents, no punctuation,
    single spaces. "Luka Dončić" -> "luka doncic", "Jaren Jackson Jr." -> "jaren jackson jr"."""
    decomposed = unicodedata.normalize("NFKD", name)
    no_accents = "".join(c for c in decomposed if not unicodedata.combining(c))
    cleaned = "".join(c if c.isalnum() or c.isspace() else " " for c in no_accents.lower())
    return " ".join(cleaned.split())