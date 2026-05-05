"""Conjugador Andaluz library.

Import this package to reuse the conjugation logic in other Python projects.
"""

from .core import (
    Conjugador,
    replace_ending,
    replace_first_h_letter,
    replace_first_x_letter,
    replace_uppercase_accent,
    replace_letter_k,
    replace_percent_symbol,
    verbo_mappings,
)

__all__ = [
    'Conjugador',
    'replace_ending',
    'replace_first_h_letter',
    'replace_first_x_letter',
    'replace_uppercase_accent',
    'replace_letter_k',
    'replace_percent_symbol',
    'verbo_mappings',
]

__version__ = '0.1.0'
