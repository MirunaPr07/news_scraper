from dataclasses import dataclass

# dataclass ca in tema la lfa
@dataclass
class NewsSource:
    key: str
    name: str
    rss_url: str

SOURCES = {} # ma ghidez dupa ea in main
SOURCES["hotnews"] = NewsSource("hotnews", "HotNews", "https://hotnews.ro/feed/")
SOURCES["digi24"] = NewsSource("digi24", "Digi24", "https://www.digi24.ro/rss")
SOURCES["g4media"] = NewsSource("g4media", "G4Media", "https://www.g4media.ro/feed")