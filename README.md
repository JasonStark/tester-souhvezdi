# Tester souhvězdí

Statická webová aplikace na procvičování souhvězdí (HTML + JavaScript, žádný server).

Aplikace: https://jasonstark.github.io/tester-souhvezdi/

Úpravy dat: v repozitáři otevřete `souhvezdi.json`, klikněte na tužku, upravte a uložte. Web se obnoví sám do pár minut.

## Soubory

- `index.html` – celá aplikace
- `souhvezdi.json` – data; nová souhvězdí přidáte jako další záznam
- `mapy/` – mapky souhvězdí (SVG bez popisků)
- `nastroje/generuj_mapy.py` – vygeneruje mapky pro nová souhvězdí (pomocný skript, aplikace ho nepotřebuje)

## Přidání nového souhvězdí

1. Do `souhvezdi.json` přidejte záznam se stejnými poli jako u ostatních (`sada` je `zima`, `jaro`, `leto` nebo `podzim`).
2. Vygenerujte mapku: stáhněte `stars.6.json` a `constellations.lines.json` z https://github.com/ofrohn/d3-celestial/tree/master/data do jedné složky a spusťte
   `python3 nastroje/generuj_mapy.py <složka_s_daty> souhvezdi.json mapy`
3. Údaje ověřte proti seznamu kurzu a seznamu IAU. Chybná data naučí chybnou odpověď.

Mapky: data d3-celestial © Olaf Frohn, BSD licence (katalog Hipparcos/XHIP).
