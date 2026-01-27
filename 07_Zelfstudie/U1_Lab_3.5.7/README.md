# U1 – Lab 3.5.7: Python Unit Testing (Zelfstudie)

## Doel
In deze zelfstudie werd geoefend met het schrijven en uitvoeren van **Python unit tests** op een geneste JSON-structuur.  
Het doel is om te controleren of specifieke sleutels correct teruggevonden worden via een recursieve zoekfunctie.

## Bestanden
- `recursive_json_search.py`  
  Bevat de functie die recursief door een JSON-object zoekt naar een opgegeven sleutel.
- `test_json_search.py`  
  Bevat unit tests geschreven met het `unittest` framework.
- `test_data.py`  
  Bevat testdata (JSON-structuur met netwerk-incidentinformatie).

## Uitgevoerde tests
Er werden **3 unit tests** uitgevoerd:
- Test of een bestaande sleutel (`issueSummary`) correct wordt gevonden
- Test of een niet-bestaande sleutel correct `None` retourneert
- Test op foutafhandeling bij ongeldige input

## Uitvoeren van de tests
De tests werden uitgevoerd met het standaard Python unittest framework:

```bash
python3 -m unittest
