Celem projektu było:
- praktyczne zastosowanie biblioteki Pandas,
- walidacja dynamicznie wprowadzanych wyrażeń,
- zabezpieczenie operacji na danych przed błędnym inputem,
- implementacja bezpiecznej funkcji przetwarzającej dane tabelaryczne.

**1. Walidacja danych**
- Dozwolone znaki w nazwie kolumny: litery i _
- Dozwolone znaki w wyrażeniu: litery, _, operatory + - *
- Sprawdzenie, czy wszystkie użyte kolumny istnieją w DataFrame

**2. Operacje na danych**
- Utworzenie kopii DataFrame
- Obliczenie nowej kolumny przy użyciu df.eval()
- Zwrócenie pustego DataFrame w przypadku błędu
