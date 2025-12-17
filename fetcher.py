import time # doar pt o pauza intre retry uri
import requests
# tb sa trimit un header user-agent pt ca unele pagini blocheaza request urile fara
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (compatible; NewsScraper/1.0; +educational-project)"
}
# ia un url si imi intoarce continutul
def fetch_url(url: str, timeout: int = 15, retries: int = 2, sleep_s: float = 0.6) -> str:
    last_exc = None # ultima exceptie
    for attempt in range(retries + 1):
        try:
            r = requests.get(url, headers = DEFAULT_HEADERS, timeout = timeout) # descarc pagina efectiv
            r.raise_for_status() # imi transform codurile returnate in exceptii daca e cazul
            r.encoding = r.apparent_encoding or r.encoding
            # dc stiu encoding ul il fol, altfel raman cu ala orig.
            return r.text # ret doar continutul dc totul a fost ok
        except Exception as exc:
            last_exc = exc
            if attempt < retries: # astept putin inainte sa incerc iar
                time.sleep(sleep_s)
            else:
                raise last_exc # nu mai am voie sa incerc
    raise last_exc
