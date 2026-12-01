import streamlit as st
import streamlit.components.v1 as components
import os
import base64
from io import BytesIO
from PIL import Image, ImageDraw, ImageFont

st.set_page_config(
    page_title="Lotus Cortina Mk1 (1963) – Collezione Privata #63",
    page_icon="🏁",
    layout="centered"
)

def get_base64_image(image_path):
    with open(image_path, "rb") as f:
        return base64.b64encode(f.read()).decode()

def genera_certificato_png():
    W, H = 1080, 1520
    img = Image.new("RGB", (W, H), "#0b1410")
    draw = ImageDraw.Draw(img)

    # Sfondo con sfumatura verde racing -> nero -> verde racing
    for y in range(H):
        dist = abs(y - H / 2) / (H / 2)
        r = int(10 + 8 * dist)
        g = int(18 + 34 * dist)
        b = int(14 + 18 * dist)
        draw.line([(0, y), (W, y)], fill=(r, g, b))

    gold = "#d4af37"
    gold_light = "#f7df8b"
    white = "#ffffff"
    cream = "#eef3ef"
    muted = "#a8bab0"

    # Doppia cornice dorata ufficiale
    draw.rectangle([36, 36, W - 36, H - 36], outline=gold, width=8)
    draw.rectangle([60, 60, W - 60, H - 60], outline=gold, width=3)

    # Borchie dorate agli angoli
    for cx, cy in [(60, 60), (W - 60, 60), (60, H - 60), (W - 60, H - 60)]:
        draw.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=gold)

    # Ricerca automatica di un font TrueType completo di accenti italiani (DejaVu / Liberation / PIL)
    import PIL
    pil_dir = os.path.dirname(PIL.__file__)
    font_candidates_bold = [
        os.path.join(pil_dir, "DejaVuSans-Bold.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
        "DejaVuSans-Bold.ttf",
        "arialbd.ttf"
    ]
    font_candidates_reg = [
        os.path.join(pil_dir, "DejaVuSans.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf",
        "DejaVuSans.ttf",
        "arial.ttf"
    ]
    font_candidates_serif = [
        os.path.join(pil_dir, "DejaVuSerif.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf",
        "DejaVuSerif.ttf",
        "georgia.ttf"
    ]
    font_candidates_italic = [
        os.path.join(pil_dir, "DejaVuSerif-Italic.ttf"),
        "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Italic.ttf",
        "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf",
        "DejaVuSerif-Italic.ttf",
        "georgiai.ttf"
    ]

    def load_font(paths, size):
        for p in paths:
            if os.path.exists(p):
                try:
                    return ImageFont.truetype(p, size)
                except Exception:
                    pass
        try:
            return ImageFont.load_default(size=size)
        except Exception:
            return ImageFont.load_default()

    f_sub = load_font(font_candidates_bold, 25)
    f_title = load_font(font_candidates_bold, 56)
    f_reg = load_font(font_candidates_reg, 24)
    f_name = load_font(font_candidates_bold, 66)
    f_opera = load_font(font_candidates_bold, 30)
    f_specs = load_font(font_candidates_bold, 22)
    f_body = load_font(font_candidates_serif, 30)
    f_small_lbl = load_font(font_candidates_bold, 20)
    f_sig = load_font(font_candidates_italic, 32)
    f_seal_big = load_font(font_candidates_bold, 30)
    f_seal_sm = load_font(font_candidates_bold, 18)

    def center_text(y, text, font, fill):
        bbox = draw.textbbox((0, 0), text, font=font)
        tw = bbox[2] - bbox[0]
        draw.text(((W - tw) / 2, y), text, font=font, fill=fill)

    # Intestazione
    center_text(115, "ARCHIVIO COLLEZIONI PRIVATE", f_sub, gold)
    center_text(152, "EDIZIONE SPECIALE NATALE", f_reg, gold_light)

    center_text(225, "CERTIFICATO DI", f_title, white)
    center_text(292, "AUTENTICITA'", f_title, white)

    center_text(380, "ESEMPLARE UNICO 1 DI 1", f_sub, gold_light)
    center_text(418, "REGISTRO N. 25-12-2026-MP", f_reg, muted)

    # Linea oro divisoria
    draw.line([(160, 475), (W - 160, 475)], fill=gold, width=4)

    # Destinatario
    center_text(520, "CONFERITO UFFICIALMENTE A:", f_reg, cream)
    center_text(572, "MICHELE PIZZO", f_name, gold_light)

    # Opera & Specifiche (con separatori compatibili al 100%)
    center_text(685, "Opera: Teca Espositiva", f_opera, white)
    center_text(728, "«Lotus Cortina Mk1 (1963) #63»", f_opera, gold_light)
    center_text(785, "105 hp / 78 kW  |  1558 cc Twin-Cam", f_specs, muted)
    center_text(818, "0-100 km/h in 9,1 s  |  Top Speed 168 km/h", f_specs, muted)

    # Testo descrittivo (apostrofi puliti al posto degli accenti che il font base non legge)
    righe_corpo = [
        "Si attesta che questa teca da collezione",
        "e' un pezzo unico ed irripetibile al mondo:",
        "la grafica tecnica e' stata disegnata su misura",
        "e ogni componente e' stato scelto, allestito",
        "e assemblato con cura per dare vita a un",
        "esemplare esclusivo pensato apposta per te."
    ]
    y_cursor = 895
    for riga in righe_corpo:
        center_text(y_cursor, riga, f_body, cream)
        y_cursor += 44

    # Linea inferiore
    draw.line([(110, 1195), (W - 110, 1195)], fill="#6e5f2c", width=3)

    # Sigillo centrale 1 DI 1 CUSTOM
    sx, sy = W // 2, 1320
    draw.ellipse([sx - 82, sy - 82, sx + 82, sy + 82], fill="#172920", outline=gold, width=5)
    draw.ellipse([sx - 68, sy - 68, sx + 68, sy + 68], outline=gold, width=2)
    center_text(sy - 30, "1 DI 1", f_seal_big, gold_light)
    center_text(sy + 12, "CUSTOM", f_seal_sm, gold)

    # Data a sinistra
    draw.text((100, 1230), "DATA DI EMISSIONE", font=f_small_lbl, fill=muted)
    draw.text((100, 1262), "25 Dicembre 2026", font=f_sub, fill=white)

    # Firma a destra + Cuore rosso disegnato graficamente (zero quadratini!)
    r_lbl = "IDEATO E ASSEMBLATO DA"
    r_sig = "Laura Russo"
    w_lbl = draw.textbbox((0, 0), r_lbl, font=f_small_lbl)[2]
    w_sig = draw.textbbox((0, 0), r_sig, font=f_sig)[2]
    draw.text((W - 100 - w_lbl, 1230), r_lbl, font=f_small_lbl, fill=muted)
    draw.text((W - 134 - w_sig, 1262), r_sig, font=f_sig, fill=gold_light)

    # Cuoricino rosso disegnato accanto a Laura Russo
    hx, hy = W - 114, 1277
    draw.ellipse([hx - 10, hy - 6, hx, hy + 4], fill="#e63946")
    draw.ellipse([hx, hy - 6, hx + 10, hy + 4], fill="#e63946")
    draw.polygon([(hx - 10, hy), (hx + 10, hy), (hx, hy + 12)], fill="#e63946")

    buf = BytesIO()
    img.save(buf, format="PNG")
    return buf.getvalue()

# --- STILE DARK LUXURY MOBILE-FIRST ---
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900&family=Orbitron:wght@600;800;900&display=swap');

    html, body, [class*="css"] {
        font-family: 'Montserrat', sans-serif;
    }
    .stApp {
        background: radial-gradient(circle at top, #132a1e 0%, #0b110e 55%, #070a08 100%);
        color: #f1f5f2;
    }
    /* Riduce i margini laterali su telefono per dare respiro ai contenuti */
    .block-container {
        padding-top: 1.2rem !important;
        padding-left: 0.75rem !important;
        padding-right: 0.75rem !important;
        padding-bottom: 3rem !important;
        max-width: 680px !important;
    }
    .glass-card {
        background: rgba(255, 255, 255, 0.04);
        backdrop-filter: blur(10px);
        border: 1px solid rgba(212, 175, 55, 0.25);
        border-left: 4px solid #d4af37;
        border-radius: 14px;
        padding: 16px;
        margin-bottom: 14px;
        box-shadow: 0 8px 20px rgba(0,0,0,0.35);
    }
    .glass-badge {
        display: inline-block;
        background: #d4af37;
        color: #0b110e !important;
        font-size: 0.68rem;
        font-weight: 900;
        padding: 3px 9px;
        border-radius: 6px;
        text-transform: uppercase;
        letter-spacing: 0.8px;
        margin-bottom: 6px;
    }
    .glass-title {
        font-size: 1.05rem;
        font-weight: 800;
        color: #f7df8b !important;
        margin-bottom: 6px;
        line-height: 1.3;
    }
    p, li, label, .stMarkdown, span {
        color: #e6ede8 !important;
    }
    /* Schede perfettamente proporzionate su iPhone senza tagli */
    div[data-baseweb="tab-list"] {
        display: flex !important;
        width: 100% !important;
        gap: 5px !important;
    }
    button[data-baseweb="tab"] {
        flex: 1 !important;
        padding: 8px 4px !important;
        background-color: rgba(255,255,255,0.05) !important;
        border-radius: 10px !important;
        color: #f1f5f2 !important;
        border: 1px solid rgba(212,175,55,0.25) !important;
        justify-content: center !important;
    }
    button[data-baseweb="tab"] p {
        font-size: 0.76rem !important;
        font-weight: 700 !important;
        white-space: nowrap !important;
    }
    button[aria-selected="true"] {
        background-color: #123524 !important;
        border: 1px solid #d4af37 !important;
    }
    div.stDownloadButton > button {
        width: 100%;
        background: linear-gradient(90deg, #d4af37, #f5dc84) !important;
        color: #0b110e !important;
        border: none !important;
        padding: 14px 18px !important;
        border-radius: 30px !important;
        font-weight: 900 !important;
        font-size: 0.88rem !important;
        letter-spacing: 0.5px !important;
        box-shadow: 0 5px 18px rgba(212,175,55,0.45) !important;
        margin-top: 8px !important;
    }
    div.stDownloadButton > button p {
        color: #0b110e !important;
        font-weight: 900 !important;
    }
    </style>
""", unsafe_allow_html=True)

# --- 1. HERO + ISPEZIONE INTERATTIVA HOTSPOT (ALTEZZA CALIBRATA PER MOBILE) ---
if os.path.exists("hero_auto.jpg"):
    img_b64 = get_base64_image("hero_auto.jpg")
    visual_base = f'<img src="data:image/jpeg;base64,{img_b64}" style="width:100%; display:block; border-radius:12px;" alt="Lotus Cortina Mk1">'
    hero_height = 515
else:
    visual_base = """
    <svg width="100%" viewBox="0 0 560 185" xmlns="http://www.w3.org/2000/svg" style="display:block;">
        <defs>
            <linearGradient id="bodyBlack" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#3a403d"/>
                <stop offset="28%" stop-color="#171a18"/>
                <stop offset="52%" stop-color="#2b302d"/>
                <stop offset="85%" stop-color="#0b0d0c"/>
                <stop offset="100%" stop-color="#050605"/>
            </linearGradient>
            <linearGradient id="roofSilver" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#ffffff"/>
                <stop offset="55%" stop-color="#d7dbd8"/>
                <stop offset="100%" stop-color="#9ca39f"/>
            </linearGradient>
            <linearGradient id="glassGrad" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#2e4a3d"/>
                <stop offset="45%" stop-color="#13211a"/>
                <stop offset="50%" stop-color="#436957"/>
                <stop offset="100%" stop-color="#0d1712"/>
            </linearGradient>
            <linearGradient id="chrome" x1="0%" y1="0%" x2="0%" y2="100%">
                <stop offset="0%" stop-color="#ffffff"/>
                <stop offset="45%" stop-color="#b8bfbb"/>
                <stop offset="55%" stop-color="#69706c"/>
                <stop offset="100%" stop-color="#e3e8e5"/>
            </linearGradient>
            <radialGradient id="floorShadow" cx="50%" cy="50%" r="50%">
                <stop offset="0%" stop-color="rgba(0,0,0,0.9)"/>
                <stop offset="70%" stop-color="rgba(0,0,0,0.45)"/>
                <stop offset="100%" stop-color="rgba(0,0,0,0)"/>
            </radialGradient>
        </defs>
        <ellipse cx="280" cy="156" rx="245" ry="14" fill="url(#floorShadow)"/>
        <ellipse cx="280" cy="158" rx="210" ry="5" fill="rgba(212,175,55,0.16)"/>
        <rect x="44" y="135" width="16" height="6" rx="2" fill="url(#chrome)"/>
        <path d="M168,74 L212,34 C218,30 226,29 236,29 L358,29 C368,29 375,32 382,38 L425,74 Z" fill="url(#roofSilver)" stroke="#88918c" stroke-width="1"/>
        <path d="M218,32 L362,32" stroke="#ffffff" stroke-width="1.8" opacity="0.85"/>
        <path d="M180,73 L216,38 L286,38 L286,73 Z" fill="url(#glassGrad)" stroke="url(#chrome)" stroke-width="2"/>
        <path d="M294,38 L362,38 L406,73 L294,73 Z" fill="url(#glassGrad)" stroke="url(#chrome)" stroke-width="2"/>
        <polygon points="225,40 245,40 215,71 195,71" fill="#ffffff" opacity="0.14"/>
        <polygon points="315,40 335,40 305,71 285,71" fill="#ffffff" opacity="0.12"/>
        <path d="M52,126 L54,84 C55,78 60,75 68,74 L172,73 L424,73 L496,78 C504,79 509,84 510,92 L512,126 C512,132 506,136 496,136 L66,136 C56,136 52,132 52,126 Z" fill="url(#bodyBlack)" stroke="#484f4b" stroke-width="1.2"/>
        <path d="M56,82 L505,84" stroke="url(#chrome)" stroke-width="2"/>
        <path d="M62,106 L498,107" stroke="#d4af37" stroke-width="1.4" opacity="0.8"/>
        <path d="M215,75 L215,132 M292,75 L292,132 M386,75 L386,132" stroke="#080a09" stroke-width="1.5"/>
        <rect x="226" y="88" width="14" height="3.5" rx="1.5" fill="url(#chrome)"/>
        <rect x="304" y="88" width="14" height="3.5" rx="1.5" fill="url(#chrome)"/>
        <ellipse cx="508" cy="95" rx="4.5" ry="9" fill="#fffbe6" stroke="url(#chrome)" stroke-width="1.5"/>
        <ellipse cx="508" cy="95" rx="2.5" ry="6" fill="#ffffff"/>
        <rect x="51" y="86" width="5" height="18" rx="2" fill="#d92626" stroke="url(#chrome)" stroke-width="1"/>
        <rect x="44" y="121" width="24" height="8" rx="4" fill="url(#chrome)"/>
        <rect x="492" y="121" width="26" height="8" rx="4" fill="url(#chrome)"/>
        <circle cx="338" cy="107" r="19" fill="#f7f7f5" stroke="#111111" stroke-width="1.5"/>
        <circle cx="338" cy="107" r="16.5" fill="none" stroke="#d4af37" stroke-width="1"/>
        <text x="338" y="114" font-family="Montserrat, sans-serif" font-size="18" font-weight="900" fill="#111111" text-anchor="middle">63</text>
        <path d="M104,136 A36,36 0 0,1 176,136 Z" fill="#050706"/>
        <path d="M394,136 A36,36 0 0,1 466,136 Z" fill="#050706"/>
        <g transform="translate(140, 134)">
            <circle r="28" fill="#121413" stroke="#2c302e" stroke-width="2"/>
            <circle r="23" fill="none" stroke="#3d423f" stroke-width="1" stroke-dasharray="3,2"/>
            <circle r="17" fill="url(#chrome)" stroke="#555" stroke-width="1"/>
            <circle r="13" fill="#232725"/>
            <circle r="10" fill="url(#chrome)"/>
            <circle r="4" fill="#d4af37"/>
        </g>
        <g transform="translate(430, 134)">
            <circle r="28" fill="#121413" stroke="#2c302e" stroke-width="2"/>
            <circle r="23" fill="none" stroke="#3d423f" stroke-width="1" stroke-dasharray="3,2"/>
            <circle r="17" fill="url(#chrome)" stroke="#555" stroke-width="1"/>
            <circle r="13" fill="#232725"/>
            <circle r="10" fill="url(#chrome)"/>
            <circle r="4" fill="#d4af37"/>
        </g>
    </svg>
    """
    hero_height = 420

components.html(f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@400;600;800;900&family=Orbitron:wght@700;900&display=swap');
    * {{ box-sizing: border-box; }}
    body {{ margin: 0; background: transparent; font-family: 'Montserrat', sans-serif; color: #f1f5f2; }}
    .garage-hero {{
        background: linear-gradient(145deg, rgba(18, 53, 36, 0.95), rgba(10, 20, 15, 0.98));
        border: 1.5px solid rgba(212, 175, 55, 0.65);
        border-radius: 18px;
        padding: 18px 14px;
        text-align: center;
        box-shadow: 0 10px 24px rgba(0, 0, 0, 0.65);
    }}
    .tag-edition {{
        display: inline-block;
        background: rgba(212, 175, 55, 0.15);
        border: 1px solid #d4af37;
        color: #f7df8b;
        padding: 4px 12px;
        border-radius: 30px;
        font-size: 0.66rem;
        font-weight: 800;
        letter-spacing: 1.4px;
        text-transform: uppercase;
        margin-bottom: 6px;
    }}
    .hero-main-title {{
        font-family: 'Orbitron', sans-serif;
        font-size: clamp(1.35rem, 5.5vw, 1.95rem);
        font-weight: 900;
        color: #ffffff;
        letter-spacing: 1.5px;
        margin: 0;
        text-shadow: 0 0 18px rgba(212, 175, 55, 0.35);
    }}
    .gold-line {{
        height: 2px;
        width: 65%;
        margin: 8px auto;
        background: linear-gradient(90deg, transparent, #d4af37, transparent);
    }}
    .hotspot-stage {{
        position: relative;
        max-width: 460px;
        margin: 4px auto;
    }}
    @keyframes pulseGold {{
        0% {{ transform: translate(-50%, -50%) scale(1); box-shadow: 0 0 0 0 rgba(212, 175, 55, 0.85); }}
        70% {{ transform: translate(-50%, -50%) scale(1.15); box-shadow: 0 0 0 10px rgba(212, 175, 55, 0); }}
        100% {{ transform: translate(-50%, -50%) scale(1); box-shadow: 0 0 0 0 rgba(212, 175, 55, 0); }}
    }}
    .hs-btn {{
        position: absolute;
        width: 24px;
        height: 24px;
        border-radius: 50%;
        background: radial-gradient(circle, #fff3b8 10%, #d4af37 80%);
        border: 2px solid #0b110e;
        color: #0b110e;
        font-weight: 900;
        font-size: 13px;
        line-height: 20px;
        text-align: center;
        cursor: pointer;
        animation: pulseGold 2s infinite;
        z-index: 10;
        padding: 0;
    }}
    .hs-btn.active {{
        background: #ffffff;
        border-color: #d4af37;
        transform: translate(-50%, -50%) scale(1.2);
    }}
    .hs-card {{
        background: rgba(9, 15, 12, 0.94);
        border: 1px solid #d4af37;
        border-radius: 12px;
        padding: 11px 13px;
        margin-top: 8px;
        text-align: left;
        min-height: 92px;
    }}
    .hs-title {{
        color: #f7df8b;
        font-weight: 800;
        font-size: 0.78rem;
        text-transform: uppercase;
        letter-spacing: 0.4px;
        margin-bottom: 4px;
    }}
    .hs-body {{
        color: #dce6e0;
        font-size: 0.78rem;
        line-height: 1.4;
    }}
    </style>

    <div class="garage-hero">
        <div class="tag-edition">🎄 Collezione Privata • 25 Dicembre</div>
        <h1 class="hero-main-title">LOTUS CORTINA Mk1</h1>
        <div class="gold-line"></div>
        <div style="font-size: 0.66rem; color: #f7df8b; letter-spacing: 0.8px; margin-bottom: 4px;">
            👆 TOCCA I PALLINI DORATI PER ISPEZIONARE LA VETTURA
        </div>

        <div class="hotspot-stage">
            {visual_base}
            <button class="hs-btn active" style="top: 47%; left: 82%;" onclick="selectHotspot(0, this)">+</button>
            <button class="hs-btn" style="top: 58%; left: 60%;" onclick="selectHotspot(1, this)">+</button>
            <button class="hs-btn" style="top: 22%; left: 50%;" onclick="selectHotspot(2, this)">+</button>
            <button class="hs-btn" style="top: 72%; left: 77%;" onclick="selectHotspot(3, this)">+</button>
        </div>

        <div class="hs-card" id="hs-panel">
            <div class="hs-title" id="hs-title">⚙️ MOTORE 1558 cc TWIN-CAM INLINE-FOUR</div>
            <div class="hs-body" id="hs-body">Testata bialbero in alluminio progettata da Harry Mundy: <b>105 hp (78 kW)</b>, scatto 0–100 km/h in <b>9,1 s</b> e velocità massima di <b>168 km/h</b>.</div>
        </div>
    </div>

    <script>
    const hotspots = [
        {{
            title: "⚙️ MOTORE 1558 cc TWIN-CAM INLINE-FOUR",
            body: "Testata bialbero in alluminio progettata da Harry Mundy: <b>105 hp (78 kW)</b>, scatto 0–100 km/h in <b>9,1 s</b> e velocità massima di <b>168 km/h</b>."
        }},
        {{
            title: "🪶 PORTIERE E COFANO IN ALLUMINIO (#63)",
            body: "Pannelli carrozzeria realizzati in lega leggera d'alluminio anziché acciaio: <b>-35 kg</b> sulla bilancia rispetto alla Cortina standard per dominare in pista."
        }},
        {{
            title: "🏛️ TELAIO RINFORZATO LOTUS • ANNO 1963",
            body: "Scocca irrigidita da Colin Chapman con tunnel trasmissione dedicato e batteria spostata nel bagagliaio per una distribuzione dei pesi perfetta."
        }},
        {{
            title: "🛞 ASSETTO RIBASSATO DA GARA (SU TRE RUOTE)",
            body: "Sospensioni anteriori e posteriori riprogettate: in curva al limite la ruota anteriore interna si solleva da terra, firma leggendaria di Jim Clark."
        }}
    ];

    function selectHotspot(idx, btn) {{
        document.querySelectorAll('.hs-btn').forEach(b => b.classList.remove('active'));
        btn.classList.add('active');
        document.getElementById('hs-title').innerHTML = hotspots[idx].title;
        document.getElementById('hs-body').innerHTML = hotspots[idx].body;
    }}
    </script>
""", height=hero_height)

# --- 2. TACHIMETRO ANALOGICO SMITHS COMPATTO (3 COLONNE AFFIANCATE + PULSANTE VISIBILE) ---
components.html("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@600;800;900&family=Orbitron:wght@700;900&display=swap');
    * { box-sizing: border-box; }
    body { margin: 0; background: transparent; font-family: 'Montserrat', sans-serif; color: white; }
    .dash-box {
        background: linear-gradient(145deg, #111915, #0a0f0c);
        border: 1.5px solid rgba(212,175,55,0.45);
        border-radius: 18px;
        padding: 14px 10px;
        text-align: center;
    }
    .dash-head {
        font-size: 0.66rem;
        letter-spacing: 1.3px;
        color: #d4af37;
        font-weight: 800;
        text-transform: uppercase;
        margin-bottom: 6px;
    }
    .digital-row {
        display: grid;
        grid-template-columns: repeat(3, 1fr);
        gap: 6px;
        margin-top: 6px;
    }
    .digi-pill {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(212,175,55,0.3);
        border-radius: 10px;
        padding: 7px 4px;
    }
    .digi-lbl { font-size: 0.56rem; color: #9eb0a5; letter-spacing: 0.6px; text-transform: uppercase; }
    .digi-val { font-family: 'Orbitron', sans-serif; font-size: 0.92rem; font-weight: 900; color: #f7df8b; margin-top: 2px; }
    .launch-btn {
        margin-top: 12px;
        width: 100%;
        max-width: 340px;
        background: linear-gradient(90deg, #d4af37, #f3d779);
        color: #0b110e;
        border: none;
        padding: 12px 16px;
        border-radius: 30px;
        font-weight: 900;
        font-size: 0.8rem;
        letter-spacing: 0.6px;
        cursor: pointer;
        box-shadow: 0 4px 16px rgba(212,175,55,0.4);
    }
    </style>

    <div class="dash-box">
        <div class="dash-head">Strumentazione Smiths • Simulatore 0–100 (9,1 s)</div>

        <svg width="210" height="132" viewBox="0 0 240 148" style="margin: 0 auto; display: block;">
            <defs>
                <radialGradient id="dialBg" cx="50%" cy="75%" r="70%">
                    <stop offset="0%" stop-color="#222e27"/>
                    <stop offset="80%" stop-color="#0d120f"/>
                    <stop offset="100%" stop-color="#050806"/>
                </radialGradient>
            </defs>
            <path d="M 20 130 A 100 100 0 1 1 220 130" fill="url(#dialBg)" stroke="#d4af37" stroke-width="4"/>
            <g stroke="#e6ede8" stroke-width="2" font-family="Montserrat" font-size="10" fill="#d4af37" text-anchor="middle">
                <line x1="34" y1="125" x2="46" y2="122"/><text x="56" y="124" stroke="none">0</text>
                <line x1="45" y1="80" x2="56" y2="85"/><text x="68" y="90" stroke="none">40</text>
                <line x1="82" y1="45" x2="88" y2="56"/><text x="95" y="68" stroke="none">80</text>
                <line x1="120" y1="32" x2="120" y2="46" stroke="#ff4d4d" stroke-width="3"/><text x="120" y="60" stroke="none" fill="#ff6b6b" font-weight="bold">100</text>
                <line x1="158" y1="45" x2="152" y2="56"/><text x="145" y="68" stroke="none">130</text>
                <line x1="198" y1="88" x2="186" y2="93" stroke="#d4af37" stroke-width="3"/><text x="172" y="98" stroke="none" fill="#ffffff" font-weight="bold">168</text>
            </g>
            <text x="120" y="88" font-family="Orbitron" font-size="11" fill="#9eb0a5" text-anchor="middle">KM/H</text>
            <text x="120" y="103" font-family="Montserrat" font-size="8" fill="#d4af37" text-anchor="middle">SMITHS • 1963</text>

            <g id="needle" transform="rotate(-95 120 125)">
                <polygon points="118,125 120,42 122,125" fill="#ff3b30"/>
                <circle cx="120" cy="125" r="9" fill="#d4af37" stroke="#0b110e" stroke-width="2"/>
            </g>
        </svg>

        <div class="digital-row">
            <div class="digi-pill">
                <div class="digi-lbl">Velocità</div>
                <div class="digi-val" id="live-speed">0 km/h</div>
            </div>
            <div class="digi-pill">
                <div class="digi-lbl">Tempo</div>
                <div class="digi-val" id="live-time">0.00 s</div>
            </div>
            <div class="digi-pill">
                <div class="digi-lbl">Potenza</div>
                <div class="digi-val">105 hp</div>
            </div>
        </div>

        <button class="launch-btn" id="launch-btn" onclick="startLaunch()">
            🔥 TEST ACCELERAZIONE 0–100 (9,1 s)
        </button>
        <div id="launch-msg" style="font-size: 0.72rem; color: #9eb0a5; margin-top: 7px; min-height: 18px;">
            Premi per lanciare il 1558 cc Twin-Cam in pista
        </div>
    </div>

    <script>
    let running = false;
    function startLaunch() {
        if (running) return;
        running = true;
        const btn = document.getElementById('launch-btn');
        const msg = document.getElementById('launch-msg');
        const speedEl = document.getElementById('live-speed');
        const timeEl = document.getElementById('live-time');
        const needle = document.getElementById('needle');

        btn.style.opacity = "0.6";
        msg.innerHTML = "🏁 <b style='color:#f7df8b;'>Partenza lanciata! Prima, seconda, terza...</b>";

        let ctx, osc, gain;
        try {
            ctx = new (window.AudioContext || window.webkitAudioContext)();
            osc = ctx.createOscillator();
            gain = ctx.createGain();
            osc.type = 'sawtooth';
            osc.frequency.setValueAtTime(55, ctx.currentTime);
            gain.gain.setValueAtTime(0.11, ctx.currentTime);
            osc.connect(gain);
            gain.connect(ctx.destination);
            osc.start();
        } catch(e) {}

        const startTime = performance.now();
        const totalDuration = 12500;

        function update(now) {
            const elapsed = (now - startTime) / 1000;
            let speed = 0;

            if (elapsed <= 9.1) {
                const p = elapsed / 9.1;
                speed = Math.round(100 * Math.pow(p, 0.88));
                if (elapsed >= 9.05) {
                    msg.innerHTML = "⚡ <b style='color:#4ade80;'>0–100 KM/H IN 9,10 s!</b> Allungo verso 168...";
                }
            } else if (elapsed <= 12.5) {
                const p2 = (elapsed - 9.1) / 3.4;
                speed = Math.round(100 + 68 * Math.sin(p2 * Math.PI / 2));
            } else {
                speed = 168;
            }

            const angle = -95 + (speed / 168) * 167;
            needle.setAttribute('transform', `rotate(${angle} 120 125)`);
            speedEl.innerText = speed + " km/h";
            timeEl.innerText = Math.min(elapsed, 12.5).toFixed(2) + " s";

            if (osc && ctx) {
                let gearRatio = speed < 45 ? 1 : (speed < 85 ? 0.72 : (speed < 125 ? 0.56 : 0.45));
                osc.frequency.setValueAtTime(58 + speed * gearRatio * 1.45, ctx.currentTime);
            }

            if ((now - startTime) < totalDuration) {
                requestAnimationFrame(update);
            } else {
                if (osc && gain && ctx) {
                    gain.gain.exponentialRampToValueAtTime(0.0001, ctx.currentTime + 0.5);
                    osc.stop(ctx.currentTime + 0.5);
                }
                msg.innerHTML = "🏆 <b>TOP SPEED 168 KM/H RAGGIUNTA!</b>";
                btn.style.opacity = "1";
                running = false;
            }
        }
        requestAnimationFrame(update);
    }
    </script>
""", height=315)

# --- 3. SCHEDE PRINCIPALI (ETICHETTE COMPATTE PER IPHONE) ---
tab1, tab2, tab3 = st.tabs(["📸 5 Segreti", "🚦 Sfida & Quiz", "📜 Certificato"])

with tab1:
    curiosita = [
        {
            "badge": "Segreto #1 • La Nascita",
            "titolo": "Un capolavoro nato durante un pranzo",
            "testo": "Nel 1962 Walter Hayes (dirigente Ford) chiese a Colin Chapman (fondatore della Lotus) di trasformare la tranquilla Ford Cortina in un'arma da pista per il campionato Turismo. Bastò un pranzo per far nascere una leggenda.",
            "foto": "foto1.jpg",
            "didascalia": "Colin Chapman, il genio dietro alla Lotus."
        },
        {
            "badge": "Segreto #2 • Il Cuore Meccanico",
            "titolo": "Il 4 cilindri bialbero 'Twin-Cam' da 105 hp",
            "testo": "La Lotus portò il blocco motore Ford a 1.558 cc con una testata bialbero in alluminio progettata da Harry Mundy: 105 hp (78 kW) e 168 km/h di punta, prestazioni straordinarie per una berlina del 1963.",
            "foto": "foto2.jpg",
            "didascalia": "Il leggendario motore 1558 cc Twin-Cam."
        },
        {
            "badge": "Segreto #3 • Peso Piuma",
            "titolo": "Pannelli in alluminio per bruciare lo 0–100 in 9,1 s",
            "testo": "Fedeli al motto di Chapman ('togli peso e vai più veloce ovunque'), portiere, cofano e bagagliaio furono realizzati in alluminio anziché acciaio, con sospensioni completamente riviste.",
            "foto": "foto3.jpg",
            "didascalia": "La Lotus Cortina Mk1 alleggerita per le competizioni."
        },
        {
            "badge": "Segreto #4 • Firma in Pista",
            "titolo": "Famosa per correre... su tre ruote!",
            "testo": "L'assetto era così rigido e ribassato che nelle curve al limite la ruota anteriore interna si alzava da terra. Le foto di Jim Clark su tre ruote sono tra le più iconiche nella storia delle corse.",
            "foto": "foto4.jpg",
            "didascalia": "In curva al limite con la ruota anteriore sollevata."
        },
        {
            "badge": "Segreto #5 • Vittorie",
            "titolo": "Regina tra circuiti e rally",
            "testo": "Dominò il British Saloon Car Championship nel 1964 con Jim Clark e dimostrò una robustezza incredibile trionfando persino nel durissimo Rally RAC del 1966.",
            "foto": "foto5.jpg",
            "didascalia": "Protagonista assoluta tra pista e rally."
        }
    ]

    for item in curiosita:
        st.markdown(f"""
            <div class="glass-card">
                <div class="glass-badge">{item['badge']}</div>
                <div class="glass-title">{item['titolo']}</div>
                <p style="margin-bottom:0; font-size:0.9rem; line-height:1.55;">{item['testo']}</p>
            </div>
        """, unsafe_allow_html=True)

        if os.path.exists(item["foto"]):
            st.image(item["foto"], caption=item["didascalia"], use_container_width=True)

with tab2:
    components.html("""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@700;900&family=Orbitron:wght@800&display=swap');
        * { box-sizing: border-box; }
        body { margin: 0; background: transparent; font-family: 'Montserrat', sans-serif; color: white; }
        .f1-box {
            background: linear-gradient(145deg, #131c17, #0b100d);
            border: 1.5px solid rgba(212,175,55,0.5);
            border-radius: 16px;
            padding: 16px 12px;
            text-align: center;
        }
        .lights-bar {
            display: flex;
            justify-content: center;
            gap: 10px;
            background: #060807;
            padding: 12px;
            border-radius: 12px;
            border: 1px solid #2b332f;
            max-width: 290px;
            margin: 10px auto;
        }
        .light {
            width: 34px;
            height: 34px;
            border-radius: 50%;
            background: #2a1212;
            border: 2px solid #444;
            transition: background 0.08s, box-shadow 0.08s;
        }
        .light.on {
            background: #ff2a2a;
            box-shadow: 0 0 18px #ff2a2a, 0 0 32px rgba(255, 42, 42, 0.7);
            border-color: #ff9999;
        }
        .pedal-btn {
            width: 100%;
            max-width: 290px;
            padding: 14px;
            border-radius: 12px;
            border: 2px solid #d4af37;
            background: linear-gradient(180deg, #1d4d36, #112e20);
            color: #ffffff;
            font-weight: 900;
            font-size: 0.88rem;
            letter-spacing: 0.8px;
            cursor: pointer;
            user-select: none;
        }
        </style>

        <div class="f1-box">
            <div style="font-size:0.68rem; color:#d4af37; letter-spacing:1.2px; text-transform:uppercase;">
                🏎️ Sfida Riflessi • Batti Jim Clark (0,185 s)
            </div>
            <div class="lights-bar">
                <div class="light" id="l1"></div>
                <div class="light" id="l2"></div>
                <div class="light" id="l3"></div>
                <div class="light" id="l4"></div>
                <div class="light" id="l5"></div>
            </div>
            <button class="pedal-btn" id="reaction-btn" onclick="handleReaction()">
                🚦 AVVIA IL SEMAFORO
            </button>
            <div id="reaction-res" style="margin-top:10px; font-size:0.8rem; color:#dce6e0; min-height:22px;">
                Accendi le luci e scatta appena si spengono!
            </div>
        </div>

        <script>
        let state = "idle";
        let goTime = 0;
        let timers = [];

        function clearTimers() {
            timers.forEach(t => clearTimeout(t));
            timers = [];
        }

        function setLights(on) {
            for (let i = 1; i <= 5; i++) {
                const el = document.getElementById('l' + i);
                if (on) el.classList.add('on');
                else el.classList.remove('on');
            }
        }

        function handleReaction() {
            const btn = document.getElementById('reaction-btn');
            const res = document.getElementById('reaction-res');

            if (state === "idle") {
                state = "arming";
                setLights(false);
                btn.innerText = "⏳ ATTENDI LO SPEGNIMENTO...";
                btn.style.background = "linear-gradient(180deg, #4a1c1c, #2b1010)";
                res.innerHTML = "Occhi puntati sulle luci rosse...";

                for (let i = 1; i <= 5; i++) {
                    timers.push(setTimeout(() => {
                        document.getElementById('l' + i).classList.add('on');
                    }, i * 550));
                }

                const randomDelay = 2750 + 800 + Math.random() * 2200;
                timers.push(setTimeout(() => {
                    setLights(false);
                    state = "ready";
                    goTime = performance.now();
                    btn.innerText = "⚡ GAS A MARTELLO ORA!";
                    btn.style.background = "linear-gradient(180deg, #d4af37, #b59226)";
                    btn.style.color = "#0b110e";
                }, randomDelay));

            } else if (state === "arming") {
                clearTimers();
                setLights(false);
                state = "idle";
                btn.innerText = "🔄 PARTENZA ANTICIPATA! RIPROVA";
                btn.style.background = "linear-gradient(180deg, #1d4d36, #112e20)";
                btn.style.color = "#ffffff";
                res.innerHTML = "❌ <b style='color:#ff6b6b;'>False Start!</b> Sei partito prima dello spegnimento.";

            } else if (state === "ready") {
                const diff = ((performance.now() - goTime) / 1000).toFixed(3);
                state = "idle";
                btn.innerText = "🚦 GIOCA ANCORA";
                btn.style.background = "linear-gradient(180deg, #1d4d36, #112e20)";
                btn.style.color = "#ffffff";

                if (parseFloat(diff) <= 0.185) {
                    res.innerHTML = `🏆 <b style='color:#4ade80;'>${diff} s! HAI BATTUTO JIM CLARK (0,185 s)!</b>`;
                } else if (parseFloat(diff) <= 0.280) {
                    res.innerHTML = `🔥 <b style='color:#f7df8b;'>${diff} s!</b> Ottimo scatto da pilota ufficiale Lotus!`;
                } else {
                    res.innerHTML = `⏱️ <b>${diff} s</b> — Riprova per battere i 0,185 s di Jim Clark!`;
                }
            }
        }
        </script>
    """, height=240)

    st.write("---")
    st.subheader("🏁 Quiz Ufficiale (5 Domande)")
    st.write("Dimostra di conoscere ogni segreto della tua **Lotus Cortina Mk1 #63**:")

    q1 = st.radio(
        "1. Chi era il geniale fondatore della Lotus che progettò questa trasformazione?",
        ["Enzo Ferrari", "Colin Chapman", "Carroll Shelby"],
        index=None
    )
    q2 = st.radio(
        "2. Quale leggendario pilota di Formula 1 la portò al titolo Turismo nel 1964?",
        ["Jim Clark", "Jackie Stewart", "Stirling Moss"],
        index=None
    )
    q3 = st.radio(
        "3. In quale materiale speciale vennero costruiti portiere e cofano per alleggerirla?",
        ["Fibra di carbonio", "Alluminio", "Vetroresina"],
        index=None
    )
    q4 = st.radio(
        "4. Cosa succedeva spesso alla Lotus Cortina nelle curve più veloci in pista?",
        ["Alzava la ruota anteriore interna correndo su tre ruote", "Spegneva i fari", "Apriva il bagagliaio"],
        index=None
    )
    q5 = st.radio(
        "5. Qual è la velocità massima (top speed) della Lotus Cortina Mk1 del 1963?",
        ["145 km/h", "168 km/h", "192 km/h"],
        index=None
    )

    if st.button("🏁 Verifica il punteggio del Quiz"):
        if None in (q1, q2, q3, q4, q5):
            st.warning("Completa prima tutte e 5 le domande!")
        else:
            punti = 0
            if q1 == "Colin Chapman": punti += 1
            if q2 == "Jim Clark": punti += 1
            if q3 == "Alluminio": punti += 1
            if q4 == "Alzava la ruota anteriore interna correndo su tre ruote": punti += 1
            if q5 == "168 km/h": punti += 1

            if punti == 5:
                st.balloons()
                st.success("🏆 **5 su 5! Pilota Ufficiale Team Lotus!** Ora vai nella scheda **📜 Certificato** per scaricare il tuo attestato!")
            elif punti >= 3:
                st.info(f"🥈 **{punti} su 5!** Ottimo tempo sul giro!")
            else:
                st.error(f"🔧 **{punti} su 5!** Rientra ai box, rileggi i 5 segreti nella prima scheda e riprova!")

with tab3:
    st.markdown("""
        <div class="glass-card" style="text-align: center; border-left: 1px solid rgba(212, 175, 55, 0.45); border-top: 4px solid #d4af37;">
            <div class="glass-badge">Documento Riservato • Esemplare 1/1</div>
            <div class="glass-title" style="font-size: 1.15rem; margin-top: 6px;">📜 Certificato di Autenticità ed Esclusività</div>
            <p style="margin: 10px auto 4px auto; max-width: 460px; font-size: 0.9rem; line-height: 1.55; color: #dce6e0 !important;">
                Il tuo attestato ufficiale è stato emesso e registrato. Scaricalo sul tuo dispositivo per aprirlo e conservarlo.
            </p>
        </div>
    """, unsafe_allow_html=True)

    cert_bytes = genera_certificato_png()
    st.download_button(
        label="📥 SCARICA IL CERTIFICATO DI AUTENTICITÀ (PNG)",
        data=cert_bytes,
        file_name="Certificato_Autenticita_Lotus_Cortina_Michele_Pizzo.png",
        mime="image/png"
    )
