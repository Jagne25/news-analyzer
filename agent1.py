import os
from dotenv import load_dotenv
from anthropic import Anthropic

load_dotenv()
client = Anthropic(api_key=os.getenv("ANTHROPIC_API_KEY"))


def over_financie(clanok):
    """Agent 1 — Checker: rozhodne, či je článok o financiách. Vráti 'ano'/'nie'/'chyba'."""
    try:
        odpoved = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=10,
            messages=[{"role": "user", "content":
                f"Je tento článok o financiách? Odpovedz len 'ano' alebo 'nie'. Článok: {clanok}"
            }]
        )
        return odpoved.content[0].text.strip().lower()
    except Exception as e:
        print(f"Agent 1 zlyhal: {e}")
        return "chyba"


def analyzuj_clanok(clanok):
    """Agent 2 — Interpreter: vytiahne sentiment a kľúčové fakty. Vráti text alebo 'chyba'."""
    try:
        odpoved = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=300,
            messages=[{"role": "user", "content":
                f"Analyzuj tento finančný článok. Uveď: 1) sentiment (pozitívny/negatívny/neutrálny), "
                f"2) kľúčové fakty. Buď stručný. Odpovedz čistým textom bez formátovania (bez # a *). "
                f"Článok: {clanok}"
            }]
        )
        return odpoved.content[0].text
    except Exception as e:
        print(f"Agent 2 zlyhal: {e}")
        return "chyba"


def napis_zhrnutie(analyza):
    """Agent 3 — Writer: z analýzy spraví 3-vetové zhrnutie pre čitateľa. Vráti text alebo 'chyba'."""
    try:
        odpoved = client.messages.create(
            model="claude-haiku-4-5-20251001",
            max_tokens=150,
            messages=[{"role": "user", "content":
                f"Na základe tejto analýzy napíš 3-vetové zhrnutie pre bežného čitateľa. "
                f"Čistý text, bez formátovania. Analýza: {analyza}"
            }]
        )
        return odpoved.content[0].text
    except Exception as e:
        print(f"Agent 3 zlyhal: {e}")
        return "chyba"


def spracuj_clanok(clanok):
    """Riadi celú pipeline: Checker -> Interpreter -> Writer."""
    vysledok = over_financie(clanok)
    print(f"Agent 1 (Checker) rozhodol: {vysledok}")

    if vysledok == "chyba":
        print("→ Agent 1 zlyhal (API/sieť). Pipeline sa bezpečne zastavuje.")
        return

    if "ano" in vysledok or "áno" in vysledok:
        print("→ Článok je o financiách. Spúšťam Agenta 2.\n")

        analyza = analyzuj_clanok(clanok)
        if analyza == "chyba":
            print("→ Agent 2 zlyhal (API/sieť). Pipeline sa bezpečne zastavuje.")
            return
        print("Agent 2 (Interpreter) vrátil:")
        print(analyza)

        zhrnutie = napis_zhrnutie(analyza)
        if zhrnutie == "chyba":
            print("→ Agent 3 zlyhal (API/sieť). Pipeline sa bezpečne zastavuje.")
            return
        print("\nAgent 3 (Writer) vrátil finálne zhrnutie:")
        print(zhrnutie)
    else:
        print("→ Článok nie je o financiách. Zastavujem pipeline.")


if __name__ == "__main__":
    clanok = "Bitcoin dnes stúpol o 8% po tom, čo Fed oznámil zníženie úrokových sadzieb."
    spracuj_clanok(clanok)
