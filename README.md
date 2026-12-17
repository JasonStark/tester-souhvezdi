# Tester souhvězdí

Statická webová aplikace na procvičování souhvězdí (HTML + JavaScript, žádný server).

## Soubory

- `index.html` – celá aplikace
- `souhvezdi.json` – data; nová souhvězdí přidáte jako další záznam
- `mapy/` – mapky souhvězdí (SVG bez popisků)
- `nastroje/generuj_mapy.py` – vygeneruje mapky pro nová souhvězdí (nenahrává se na web)

## Zveřejnění na GitHub Pages (zdarma)

Návštěvníci žádný účet nepotřebují, stačí jim odkaz. Účet potřebujete jen vy, abyste stránku nahrál.

1. Založte si účet na github.com.
2. Vytvořte nový repozitář (tlačítko New), například `tester-souhvezdi`, typ **Public**. Na bezplatném účtu GitHub Pages fungují jen u veřejných repozitářů.
3. V repozitáři klikněte na „uploading an existing file“ a přetáhněte `index.html`, `souhvezdi.json` a celou složku `mapy`. Potvrďte tlačítkem Commit changes.
4. Otevřete Settings → Pages. U „Source“ zvolte „Deploy from a branch“, větev `main`, složku `/ (root)` a dejte Save.
5. Po 1–2 minutách bude aplikace na adrese `https://<vaše-jméno>.github.io/tester-souhvezdi/`.

Aktualizace dat: v repozitáři otevřete `souhvezdi.json`, klikněte na tužku, upravte a uložte. Web se obnoví sám.

## Přidání nového souhvězdí

1. Do `souhvezdi.json` přidejte záznam se stejnými poli jako u ostatních (`sada` je `zima`, `jaro`, `leto` nebo `podzim`).
2. Vygenerujte mapku: stáhněte `stars.6.json` a `constellations.lines.json` z https://github.com/ofrohn/d3-celestial/tree/master/data do jedné složky a spusťte
   `python3 nastroje/generuj_mapy.py <složka_s_daty> souhvezdi.json mapy`
3. Údaje ověřte proti seznamu kurzu a seznamu IAU. Chybná data naučí chybnou odpověď.

Mapky: data d3-celestial © Olaf Frohn, BSD licence (katalog Hipparcos/XHIP).
