from scraper_news import fetch_rss
from agent1 import spracuj_clanok


def ocisti_titulok(raw_text):
    """Odstráni URL odkaz z konca raw_text, vráti len čistý titulok."""
    return raw_text.split("http")[0].strip()


# Vezmi prvý reálny článok zo scrapera namiesto pevne napísaného textu
prvy_clanok = next(fetch_rss())
clanok = ocisti_titulok(prvy_clanok["raw_text"])

print(f"Zdroj: {prvy_clanok['source']}")
print(f"Článok: {clanok}\n")

spracuj_clanok(clanok)
