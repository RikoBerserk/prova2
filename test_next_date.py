import pytest
# Importiamo le funzioni dal tuo file originale (assumendo che si chiami next_date_calculator.py)
from NextDateCalculator import is_leap_year, get_days_in_month, get_next_date

def test_is_leap_year():
    assert is_leap_year(2024) is True   # Bisestile standard
    assert is_leap_year(2000) is True   # Bisestile secolo (divisibile per 400)
    assert is_leap_year(2023) is False  # Non bisestile

def test_get_days_in_month():
    assert get_days_in_month(2024, 2) == 29  # Febbraio bisestile
    assert get_days_in_month(2023, 2) == 28  # Febbraio normale
    assert get_days_in_month(2026, 1) == 31  # Gennaio

def test_get_next_date_increment_day():
    # Caso in cui avanza solo il giorno
    assert get_next_date(2026, 7, 15) == "2026-07-16"

def test_get_next_date_increment_month():
    # Caso fine mese: deve passare al mese dopo
    assert get_next_date(2026, 7, 31) == "2026-08-01"

def test_get_next_date_increment_year():
    # Caso fine anno: deve passare al 1° Gennaio dell'anno dopo
    assert get_next_date(2026, 12, 31) == "2027-01-01"