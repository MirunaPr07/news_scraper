# News Scraper (RSS + content keyword search)

Script Python care:
- ia RSS-uri din mai multe surse
- descarca articolele
- cauta un cuvant/expresie in continutul paginii
- exporta rezultatele intr-un fisier JSON

## Exemplu rulare:
```bash
python3 main.py "romania" --sources hotnews g4media --since-days 3 --limit 10 --out results.json