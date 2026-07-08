"""Wunschzettel-App im VfB-Stuttgart-Look.

Zwei Tabs (Liam & Nela), Wünsche mit Strich-Priorisierung wie auf dem
handgeschriebenen Zettel: je weiter die Striche gehen, desto besser ist
das Geschenk!
"""

import html
import json
from pathlib import Path

import streamlit as st

# ---------------------------------------------------------------- Konstanten

DATA_FILE = Path(__file__).parent / "wuensche.json"
ASSETS = Path(__file__).parent / "assets"
MAX_STRICHE = 20

VFB_ROT = "#E2001A"
VFB_GELB = "#FDC300"
TINTE = "#1a1a2e"

# Liams Wünsche vom Zettel (Reihenfolge wie auf dem Papier, Striche = Balkenlänge)
LIAM_START = [
    ("Orangenes VfB-Trikot", 20),
    ("Orangene VfB-Hose", 19),
    ("VfB-Jacke (so wie Papa oder Nela eine hat)", 17),
    ("Andere VfB-Sachen", 15),
    ("Schwarzer Rucksack mit weißem Nike-Zeichen", 12),
    ("Anderer schwarzer Rucksack, der cool aussieht", 8),
    ("Schwarzer Roller mit kleinen Rädern", 12),
    ("FS-Footballsocks in Weiß", 13),
    ("Weiße VfB-Socken", 12),
    ("Trampolin (groß, federnd)", 20),
    ("Geld (je nachdem, wie viel 😄 – ne, Spaß 😊)", 13),
    ("Überraschen lassen", 15),
    ("Chris-Führich-Poster vom VfB, das cool aussieht", 16),
    ("Aymen-Poster, das cool aussieht", 17),
    ("VfB-Poster, das cool aussieht", 14),
    ("Weiße AirPods", 14),
    ("Süßigkeiten", 10),
    ("Gutschein: Kino", 10),
    ("Gutschein: Berolino", 11),
    ("Gutschein: Tripsdrill", 12),
    ("Gutschein: Europapark", 13),
    ("Gutschein: woanders was Cooles", 9),
    ("VfB-Karten", 12),
    ("Aymen-Konzert (auch mit Amo okay)", 15),
    ("Coole, schwarze VfB-Kappe", 11),
    ("Mega cooles Buch", 10),
    ("iPhone 17 Pro mit 2 TB", 17),
    ("Mega cooles Spiel", 13),
]

DEFAULT_DATA = {
    "Liam": [{"wunsch": w, "striche": s} for w, s in LIAM_START],
    "Nela": [],
}

# ---------------------------------------------------------------- Daten

def load_data() -> dict:
    if DATA_FILE.exists():
        try:
            data = json.loads(DATA_FILE.read_text(encoding="utf-8"))
            for kind in DEFAULT_DATA:
                data.setdefault(kind, [])
            return data
        except (json.JSONDecodeError, OSError):
            pass
    save_data(DEFAULT_DATA)
    return json.loads(json.dumps(DEFAULT_DATA))


def save_data(data: dict) -> None:
    DATA_FILE.write_text(
        json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8"
    )


# ---------------------------------------------------------------- Seite

st.set_page_config(
    page_title="Wunschzettel – VfB Edition",
    page_icon="⚪",
    layout="centered",
    initial_sidebar_state="collapsed",
)

st.markdown(
    f"""
    <style>
    /* kompakter Seitenrand, gut für Handy-Bildschirme */
    .block-container {{
        padding-top: 1.2rem;
        padding-bottom: 3rem;
        max-width: 720px;
    }}
    #MainMenu, footer {{ visibility: hidden; }}

    /* Trikot-Kopf mit rotem Brustring */
    .jersey {{
        background: #ffffff;
        border: 2px solid {TINTE};
        border-radius: 14px;
        overflow: hidden;
        margin-bottom: 1rem;
        box-shadow: 3px 3px 0 rgba(26, 26, 46, 0.15);
    }}
    .jersey-top {{
        padding: 0.9rem 1rem 0.6rem 1rem;
        text-align: center;
    }}
    .jersey-top h1 {{
        margin: 0;
        font-size: 1.6rem;
        color: {TINTE};
        letter-spacing: 0.02em;
    }}
    .jersey-top .untertitel {{
        color: #555;
        font-size: 0.95rem;
        margin-top: 0.15rem;
    }}
    .brustring {{
        background: {VFB_ROT};
        color: #ffffff;
        text-align: center;
        font-weight: 700;
        font-size: 0.9rem;
        padding: 0.45rem 0.8rem;
        border-top: 3px solid {TINTE};
        border-bottom: 3px solid {TINTE};
    }}
    .jersey-bottom {{
        height: 10px;
        background: #ffffff;
    }}

    /* Wunsch-Zeile mit Strichel-Balken wie auf dem Zettel */
    .wunsch {{
        margin-bottom: 0.85rem;
    }}
    .wunsch-kopf {{
        display: flex;
        justify-content: space-between;
        align-items: baseline;
        gap: 0.5rem;
        margin-bottom: 0.25rem;
    }}
    .wunsch-name {{
        color: {TINTE};
        font-weight: 600;
        font-size: 1rem;
        line-height: 1.25;
    }}
    .wunsch-wert {{
        color: #666;
        font-size: 0.8rem;
        white-space: nowrap;
    }}
    .balken-rahmen {{
        border: 2px solid {TINTE};
        border-radius: 3px;
        height: 26px;
        background: #ffffff;
        overflow: hidden;
    }}
    .balken-striche {{
        height: 100%;
        background: repeating-linear-gradient(
            97deg,
            {VFB_ROT} 0px, {VFB_ROT} 3px,
            transparent 3px, transparent 9px
        );
        border-right: 2px solid {TINTE};
        box-sizing: border-box;
    }}
    .top-wunsch .wunsch-name::after {{
        content: " ⭐";
    }}

    /* Spielerkarten – bleiben auch auf dem Handy nebeneinander */
    .spieler-reihe {{
        display: flex;
        gap: 0.8rem;
        margin-bottom: 1rem;
    }}
    .spieler-karte {{
        flex: 1 1 0;
        min-width: 0;
    }}
    .spieler-karte img {{
        width: 100%;
        aspect-ratio: 4 / 5;
        object-fit: cover;
        border: 2px solid {TINTE};
        border-radius: 12px;
        box-shadow: 3px 3px 0 rgba(26, 26, 46, 0.15);
        display: block;
    }}
    .spieler-name {{
        text-align: center;
        font-weight: 700;
        color: {TINTE};
        margin: 0.35rem 0 0 0;
        font-size: 1rem;
    }}
    .spieler-name .nummer {{
        color: {VFB_ROT};
    }}
    .bild-quelle {{
        text-align: center;
        color: #999;
        font-size: 0.65rem;
        margin-top: 0.1rem;
        line-height: 1.3;
    }}

    .leer-hinweis {{
        border: 2px dashed {TINTE};
        border-radius: 10px;
        padding: 1.2rem 1rem;
        text-align: center;
        color: #555;
        background: #ffffff;
        margin-bottom: 1rem;
    }}

    /* Tabs etwas größer für Finger auf dem Handy */
    button[data-baseweb="tab"] {{
        font-size: 1.05rem !important;
        padding-top: 0.6rem !important;
        padding-bottom: 0.6rem !important;
        flex: 1;
    }}

    @media (max-width: 640px) {{
        .jersey-top h1 {{ font-size: 1.3rem; }}
        .wunsch-name {{ font-size: 0.95rem; }}
    }}
    </style>
    """,
    unsafe_allow_html=True,
)

st.markdown(
    """
    <div class="jersey">
      <div class="jersey-top">
        <h1>⚪🔴 Wunschzettel 🔴⚪</h1>
        <div class="untertitel">VfB-Edition &middot; furchtlos und treu</div>
      </div>
      <div class="brustring">Je weiter die Striche gehen, desto besser ist das Geschenk!</div>
      <div class="jersey-bottom"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

@st.cache_data
def bild_als_base64(dateiname: str) -> str:
    import base64

    return base64.b64encode((ASSETS / dateiname).read_bytes()).decode("ascii")


def spielerkarte(dateiname: str, nummer: int, name: str, lizenz: str) -> str:
    return (
        '<div class="spieler-karte">'
        f'<img src="data:image/jpeg;base64,{bild_als_base64(dateiname)}" alt="{html.escape(name)}">'
        f'<p class="spieler-name"><span class="nummer">{nummer}</span> {html.escape(name)}</p>'
        f'<p class="bild-quelle">Foto: Jeollo von VfB-exklusiv.de,<br>{lizenz}, Wikimedia Commons</p>'
        "</div>"
    )


if "daten" not in st.session_state:
    st.session_state.daten = load_data()

daten = st.session_state.daten


def wunsch_html(name: str, striche: int, ist_top: bool) -> str:
    breite = round(striche / MAX_STRICHE * 100)
    css = "wunsch top-wunsch" if ist_top else "wunsch"
    sicher = html.escape(name)
    return (
        f'<div class="{css}" title="{sicher}: {striche} von {MAX_STRICHE} Strichen">'
        f'<div class="wunsch-kopf">'
        f'<span class="wunsch-name">{sicher}</span>'
        f'<span class="wunsch-wert">{striche}/{MAX_STRICHE}</span>'
        f"</div>"
        f'<div class="balken-rahmen"><div class="balken-striche" style="width:{breite}%"></div></div>'
        f"</div>"
    )


def zeige_tab(kind: str) -> None:
    wuensche = daten[kind]

    if wuensche:
        sortieren = st.toggle(
            "Nach Wichtigkeit sortieren",
            key=f"sort_{kind}",
            help="Zeigt die Wünsche mit den meisten Strichen zuerst.",
        )
        anzeige = (
            sorted(wuensche, key=lambda w: w["striche"], reverse=True)
            if sortieren
            else wuensche
        )
        max_striche = max(w["striche"] for w in wuensche)
        st.markdown(
            "".join(
                wunsch_html(w["wunsch"], w["striche"], w["striche"] == max_striche)
                for w in anzeige
            ),
            unsafe_allow_html=True,
        )
        anzahl = "1 Wunsch" if len(wuensche) == 1 else f"{len(wuensche)} Wünsche"
        st.caption(f"{anzahl} auf dem Zettel · ⭐ = größter Wunsch")
    else:
        st.markdown(
            f'<div class="leer-hinweis">✏️ {html.escape(kind)}s Zettel ist noch leer.<br>'
            "Trag unten den ersten Wunsch ein!</div>",
            unsafe_allow_html=True,
        )

    st.divider()
    st.subheader("➕ Neuen Wunsch eintragen")
    with st.form(key=f"neu_{kind}", clear_on_submit=True):
        neuer_wunsch = st.text_input(
            "Was wünschst du dir?",
            key=f"text_{kind}",
            placeholder="z. B. VfB-Schal",
        )
        neue_striche = st.slider(
            "Wie viele Striche? (je mehr, desto besser das Geschenk)",
            min_value=1,
            max_value=MAX_STRICHE,
            value=10,
            key=f"striche_{kind}",
        )
        abgeschickt = st.form_submit_button("Auf den Zettel! ⚽", use_container_width=True)

    if abgeschickt:
        name = neuer_wunsch.strip()
        if not name:
            st.warning("Bitte erst einen Wunsch eintragen.")
        elif any(w["wunsch"].casefold() == name.casefold() for w in wuensche):
            st.info("Der Wunsch steht schon auf dem Zettel. 😉")
        else:
            wuensche.append({"wunsch": name, "striche": neue_striche})
            save_data(daten)
            st.rerun()

    if wuensche:
        with st.expander("🗑️ Wunsch streichen"):
            auswahl = st.selectbox(
                "Welcher Wunsch soll weg?",
                options=range(len(wuensche)),
                format_func=lambda i: wuensche[i]["wunsch"],
                key=f"loeschen_wahl_{kind}",
            )
            if st.button("Streichen", key=f"loeschen_{kind}", use_container_width=True):
                wuensche.pop(auswahl)
                save_data(daten)
                st.rerun()


tab_liam, tab_nela = st.tabs(["⚽ Liam", "🌟 Nela"])
with tab_liam:
    zeige_tab("Liam")
with tab_nela:
    zeige_tab("Nela")

st.divider()
st.markdown(
    '<div class="spieler-reihe">'
    + spielerkarte("fuehrich.jpg", 27, "Chris Führich", "CC BY 3.0")
    + spielerkarte("undav.jpg", 26, "Deniz Undav", "CC BY-SA 4.0")
    + "</div>",
    unsafe_allow_html=True,
)
