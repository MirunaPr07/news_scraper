from dataclasses import dataclass
from datetime import datetime, timezone
from typing import Optional, List
import email.utils # asta parseaza date rss
import xml.etree.ElementTree as ET # parser de xml

@dataclass
class FeedItem: # stilul in care imi organizez articolele
    title: str
    url: str
    published: Optional[datetime]
    summary: str

def transf_data(s: str) -> Optional[datetime]: # primesc data in format urat
    if not s:
        return None
    try:
        dt = email.utils.parsedate_to_datetime(s) # si transform intr un datetime cu functia din email
        if dt.tzinfo is None: # nu are timezone => consider utc
            dt = dt.replace(tzinfo = timezone.utc)
        return dt
    except Exception:
        return None

def parse_rss(xml_text: str) -> List[FeedItem]: # ii trim rss ul desc cu fetch_url si mi l intoarce organizat
    items: List[FeedItem] = []
    root = ET.fromstring(xml_text) # imi transform informatia intr un tree de elem.
    channel = root.find("channel") # in channel am fiecare item in mod normal
    if channel is not None:
        for it in channel.findall("item"):
            title = (it.findtext("title") or "").strip()
            link = (it.findtext("link") or "").strip()
            pub = transf_data((it.findtext("pubDate") or "").strip())
            desc = (it.findtext("description") or "").strip()
            if title and link:
                items.append(FeedItem(title = title, url = link, published = pub, summary = desc))
        return items
    ns = {"atom": "http://www.w3.org/2005/Atom"} # in cazul in care am un site care fol atom in loc de rss
    if root.tag.endswith("feed"):
        for e in root.findall("atom:entry", ns):
            title = (e.findtext("atom:title", default = "", namespaces = ns) or "").strip()
            link_el = e.find("atom:link", ns)
            link = ""
            if link_el is not None:
                link = (link_el.attrib.get("href") or "").strip()
            updated = (e.findtext("atom:updated", default = "", namespaces = ns) or "").strip()
            pub = None
            if updated:
                try:
                    pub = datetime.fromisoformat(updated.replace("Z", "+00:00"))
                except Exception:
                    pub = None
            summary = (e.findtext("atom:summary", default = "", namespaces = ns) or "").strip()
            if title and link:
                items.append(FeedItem(title = title, url = link, published = pub, summary = summary))
    return items
