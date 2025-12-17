import argparse # ca sa pot da argumentele din linia de comanda
from typing import List, Dict, Any, Set

from sources import SOURCES
from fetcher import fetch_url
from rss_parser import parse_rss
from content_extractor import extract_visible_text
from matcher import exact_occurrences, is_within_days
from export import write_json

def parse_args():
    # imi creez parser ul de argumente:
    p = argparse.ArgumentParser(description = "Scraper dupa cuvinte date, in rss uri de stiri")
    # singurul argument care chiar e obligatoriu: ce cuvant caut = query
    p.add_argument("query", type = str, help = "Cuvant/ expresie de cautat")
    p.add_argument("--sources", nargs = "*", default = list(SOURCES.keys()), help = f"Surse RSS(keys): {', '.join(SOURCES.keys())}")
    p.add_argument("--since-days", type = int, default = 0, help = "Doar articole mai noi decat N zile")
    p.add_argument("--limit", type = int, default = 50, help = "Max rezultate in output")
    p.add_argument("--out", type = str, default = "results.json", help = "numele fisierului JSON de output")
    p.add_argument("--timeout", type = int, default = 15, help = "Timeout requests")
    p.add_argument("--retries", type = int, default = 2, help = "Retries requests")
    return p.parse_args()

def main():
    args = parse_args()
    query = args.query.strip()
    if not query: # nu stiu ce cuv sa caut
        raise SystemExit("Query gol!!!")
    selected = []
    for key in args.sources:
        if key not in SOURCES:
            print("Nu exista sursa")
            continue ## ignor
        selected.append(SOURCES[key]) # altfel o adaug in lista
    if not selected:
        raise SystemExit("Nu am nicio sursa valida")

    results: List[Dict[str, Any]] = [] # lista articolelor care au dat match
    seen_urls: Set[str] = set() # set ca sa nu am acelasi articol in 2 surse!!
    for src in selected:
        print(f"Fetching RSS: {src.name}")
        try: # incerc sa extrag feed ul rss ului
            feed_xml = fetch_url(src.rss_url, timeout = args.timeout, retries = args.retries)
        except Exception as e:
            print("Nu s-a putut...")
            continue
        items = parse_rss(feed_xml) # transform datele extrase intr o lista de FeedItems
        print(f"{src.name}: {len(items)} articole in feed")
        for it in items:
            if len(results) >= args.limit: # daca am atins limita
                break
            if not it.url or it.url in seen_urls: # daca nu am url ul sau deja am avut articolul asta
                continue
            if not is_within_days(it.published, args.since_days if args.since_days > 0 else None): # daca nu e in intervalul pe care il vreau eu
                continue
            try: # stau sa descarc fiecare articol si sa caut in continut
                html = fetch_url(it.url, timeout = args.timeout, retries = args.retries)
                content_text = extract_visible_text(html)
            except Exception as e:
                print(f"Article fetch/parse failed for: {it.url} ({e})")
                continue
            occ = exact_occurrences(content_text, query) # vad si de cate ori apare
            if occ <= 0:
                continue
            seen_urls.add(it.url)
            result_crt = {}
            result_crt["source"] = {"key": src.key, "name": src.name}
            result_crt["query"] = query
            result_crt["title"] = it.title
            result_crt["url"] = it.url
            result_crt["published"] = it.published
            result_crt["summary"] = it.summary
            result_crt["occurrences_in_content"] = occ
            results.append(result_crt)
    output = {}
    output["query"] = query
    output["since_days"] = args.since_days
    output["sources"] = [s.key for s in selected]
    output["count"] = len(results)
    output["results"] = results
    write_json(args.out, output) # la inceputul fisierului pun descrierea rezultatului
    print(f"GATA!! {len(results)} rezultate in {args.out}")

if __name__ == "__main__":
    main()
