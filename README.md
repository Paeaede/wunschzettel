# Wunschzettel – VfB Edition ⚪🔴

Eine kleine Streamlit-App, die Liams handgeschriebenen Geburtstags-Wunschzettel
digitalisiert – inklusive der Strich-Balken vom Papier: **je weiter die Striche
gehen, desto besser ist das Geschenk!**

- Zwei Tabs: **Liam** (mit allen 28 Wünschen vom Zettel) und **Nela** (noch leer)
- Neue Wünsche lassen sich mit einem Schieberegler (1–20 Striche) eintragen
- Wünsche können sortiert und wieder gestrichen werden
- Look & Feel im Stil des VfB Stuttgart (weißes Trikot mit rotem Brustring)
- Spielerkarten von Chris Führich und Deniz Undav
- Mobil-freundliches Layout

## Bildnachweise

Die Spielerfotos in `assets/` stammen von Wikimedia Commons und sind
Creative-Commons-lizenziert (Attribution wird in der App angezeigt):

- `fuehrich.jpg` – Jeollo von VfB-exklusiv.de,
  [CC BY 3.0](https://creativecommons.org/licenses/by/3.0/),
  [Quelle](https://commons.wikimedia.org/wiki/File:Chris_fuehrich.jpg)
- `undav.jpg` – Jeollo von VfB-exklusiv.de,
  [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/),
  [Quelle](https://commons.wikimedia.org/wiki/File:Deniz_undav.jpg)

## Lokal starten

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deployment (z. B. Streamlit Community Cloud)

1. Projekt in ein GitHub-Repository pushen
2. Auf [share.streamlit.io](https://share.streamlit.io) das Repo auswählen,
   `app.py` als Einstiegspunkt angeben – fertig

**Hinweis zur Speicherung:** Die Wünsche werden in `wuensche.json` neben der App
gespeichert. Auf Streamlit Community Cloud ist das Dateisystem flüchtig – bei
einem Neustart/Redeploy der App werden dort eingetragene neue Wünsche wieder auf
den Stand aus dem Code zurückgesetzt. Für dauerhafte Speicherung müsste man
einen externen Speicher anbinden (z. B. Google Sheets oder eine kleine Datenbank).
