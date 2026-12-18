#!/usr/bin/env python3
"""Builds the partner presentation (third edition) as HTML slides, one file per language.

    python3 presentations/partner/build.py            # writes presentations/partner/medistore-{en,uk}.html
    node presentations/partner/render.js # prints them to PDF (Playwright's Chromium)

Screenshots come from the running demonstration (presentations/partner/shots-v3.js) and live in
img/<lang>/*.jpg and img/common/*.jpg. Every text is written once as L(english, ukrainian).
Fonts (Manrope, Inter, JetBrains Mono) come from Google Fonts when the PDF is printed.
"""
import html
import pathlib

HERE = pathlib.Path(__file__).parent
URL = "https://medistore.artcomplect.com"
HOST = URL.replace("https://", "")
MEM_REPO = "https://github.com/abitcipher/mem_common"
MEM_PDF = "https://github.com/abitcipher/mem_common/blob/main/presentations/MEM-presentation-{lang}.pdf"
MMD_REPO = "https://github.com/abitcipher/medimildoc"
RULEZENEX = "https://hex.pm/packages/rulezenex"


def L(en, uk):
    return {"en": en, "uk": uk}


def e(s):
    return html.escape(s, quote=True)


# ---------------------------------------------------------------------------------------------
# Words used in several places

W = {
    "footer": L("MediStore · partner presentation", "MediStore · презентація для партнерів"),
    "built": L("Built", "Працює"),
    "next": L("Next", "Далі"),
    "designed": L("Designed", "Спроєктовано"),
}

SECTIONS = [
    ("warehouse", L("Warehouse", "Склад"),
     L("Receiving, stock, the ledger, requests, catalogue and places.",
       "Приймання, залишки, журнал руху, заявки, каталог і місця.")),
    ("fleet", L("Fleet and readiness", "Автопарк і готовність"),
     L("Every ambulance on the map, why it is not ready, and the fix.",
       "Кожна бригада на мапі, чому вона не готова — і як це виправити.")),
    ("equipment", L("Equipment and maintenance", "Обладнання й обслуговування"),
     L("Ventilators, monitors and vehicles: lifecycle, work orders, safety tests.",
       "ШВЛ, монітори й автомобілі: життєвий цикл, наряди, перевірки безпеки.")),
    ("reports", L("Reports and analytics", "Звіти й аналітика"),
     L("Charts people choose for themselves, on paper, by schedule, on any screen.",
       "Графіки, які кожен обирає сам, — на папері, за розкладом, на будь-якому екрані.")),
    ("automation", L("Automation: rules and scheduler", "Автоматизація: правила й планувальник"),
     L("Business rules people read and change; background jobs on a timeline.",
       "Бізнес-правила, які люди читають і змінюють; фонові завдання на часовій шкалі.")),
    ("admin", L("Configuration and administration", "Налаштування й адміністрування"),
     L("System settings, personal profiles, roles, reference data, 15 languages, open API.",
       "Системні налаштування, особисті профілі, ролі, довідники, 15 мов, відкритий API.")),
    ("tech", L("Technology and scalability", "Технології та масштабування"),
     L("Erlang/BEAM, Ash Framework, Phoenix LiveView, GoRules, Oban, RabbitMQ.",
       "Erlang/BEAM, Ash Framework, Phoenix LiveView, GoRules, Oban, RabbitMQ.")),
    ("messaging", L("Secure messaging and integration", "Захищений обмін повідомленнями та інтеграція"),
     L("MEM mesh messenger, messenger channels, events for other systems.",
       "Mesh-месенджер MEM, канали месенджерів, події для інших систем.")),
    ("road", L("Roadmap and partnership", "Дорожня карта й партнерство"),
     L("Where MediStore is today, what comes next, and how to start a pilot.",
       "Де MediStore сьогодні, що далі і як почати пілот.")),
]
SEC = {k: (i + 1, t, s) for i, (k, t, s) in enumerate(SECTIONS)}

LANGS = [("uk", "Українська"), ("en", "English"), ("de", "Deutsch"), ("fr", "Français"), ("es", "Español"),
         ("it", "Italiano"), ("pl", "Polski"), ("ro", "Română"), ("tr", "Türkçe"), ("fi", "Suomi"),
         ("da", "Dansk"), ("lv", "Latviešu"), ("yi", "ייִדיש"), ("sv", "Svenska"), ("nb", "Norsk")]

# ---------------------------------------------------------------------------------------------
# Icons (24×24, stroke = currentColor)

ICONS = {
    "box": "M21 8l-9-5-9 5v8l9 5 9-5zM3 8l9 5 9-5M12 13v8",
    "scan": "M3 7V4h3M21 7V4h-3M3 17v3h3M21 17v3h-3M7 8v8M10 8v8M13 8v8M17 8v8",
    "truck": "M3 6h11v10H3zM14 9h4l3 3v4h-7M7 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4zM17 19a2 2 0 1 0 0-4 2 2 0 0 0 0 4z",
    "wrench": "M14.7 6.3a4 4 0 0 0 5 5L22 14l-8 8-2.3-2.3a4 4 0 0 0-5-5L4 12l8-8z",
    "chart": "M4 20V10M10 20V4M16 20v-7M22 20H2",
    "rules": "M12 3v18M5 7h14M5 7l-3 6a3 3 0 0 0 6 0zM19 7l-3 6a3 3 0 0 0 6 0z",
    "clock": "M12 21a9 9 0 1 0 0-18 9 9 0 0 0 0 18zM12 7v5l3 2",
    "gear": "M12 15a3 3 0 1 0 0-6 3 3 0 0 0 0 6zM19.4 15a1.7 1.7 0 0 0 .3 1.8l.1.1a2 2 0 1 1-2.8 2.8l-.1-.1a1.7 1.7 0 0 0-2.9 1.2V21a2 2 0 1 1-4 0v-.1a1.7 1.7 0 0 0-2.9-1.2l-.1.1a2 2 0 1 1-2.8-2.8l.1-.1A1.7 1.7 0 0 0 3 15H3a2 2 0 1 1 0-4h.1a1.7 1.7 0 0 0 1.2-2.9l-.1-.1a2 2 0 1 1 2.8-2.8l.1.1A1.7 1.7 0 0 0 9 4.6V3a2 2 0 1 1 4 0v.1a1.7 1.7 0 0 0 2.9 1.2l.1-.1a2 2 0 1 1 2.8 2.8l-.1.1A1.7 1.7 0 0 0 21 9h.1a2 2 0 1 1 0 4H21a1.7 1.7 0 0 0-1.6 2z",
    "cpu": "M6 6h12v12H6zM9 9h6v6H9zM9 2v4M15 2v4M9 18v4M15 18v4M2 9h4M2 15h4M18 9h4M18 15h4",
    "msg": "M21 15a2 2 0 0 1-2 2H7l-4 4V5a2 2 0 0 1 2-2h14a2 2 0 0 1 2 2z",
    "flag": "M4 22V4M4 4h13l-2 4 2 4H4",
    "shield": "M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10zM9 12l2 2 4-4",
    "nodes": "M5 5h4v4H5zM15 5h4v4h-4zM10 15h4v4h-4zM7 9v3h10V9M12 12v3",
    "bolt": "M13 2L3 14h9l-1 8 10-12h-9z",
    "layers": "M12 2l10 5-10 5L2 7zM2 12l10 5 10-5M2 17l10 5 10-5",
    "code": "M8 7l-5 5 5 5M16 7l5 5-5 5M14 4l-4 16",
    "doc": "M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8zM14 3v5h5",
    "pin": "M12 22s7-6.5 7-12a7 7 0 1 0-14 0c0 5.5 7 12 7 12zM12 12.5a2.5 2.5 0 1 0 0-5 2.5 2.5 0 0 0 0 5z",
    "users": "M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2M9 11a4 4 0 1 0 0-8 4 4 0 0 0 0 8zM22 21v-2a4 4 0 0 0-3-3.9M16 3.1a4 4 0 0 1 0 7.8",
    "globe": "M12 22a10 10 0 1 0 0-20 10 10 0 0 0 0 20zM2 12h20M12 2a15 15 0 0 1 0 20M12 2a15 15 0 0 0 0 20",
    "phone": "M7 2h10v20H7zM11 18h2",
    "check": "M20 6L9 17l-5-5",
}


def icon(name, cls="ic"):
    return (f'<svg class="{cls}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" '
            f'stroke-linecap="round" stroke-linejoin="round"><path d="{ICONS[name]}"/></svg>')


LOGO = """<svg viewBox="0 0 32 32" class="logo"><rect width="32" height="32" rx="8" fill="#f97316"/>
<rect x="13" y="7" width="6" height="18" rx="1.5" fill="#fff"/><rect x="7" y="13" width="18" height="6" rx="1.5" fill="#fff"/></svg>"""

# ---------------------------------------------------------------------------------------------
# Styles

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;600'
         '&family=Manrope:wght@600;700;800&display=swap" rel="stylesheet">')

CSS = """
@page { size: A4 landscape; margin: 0; }
:root { --navy:#0b1220; --navy2:#131c33; --ink:#0f172a; --muted:#5b6478; --line:#e5e8ef; --bg:#f5f6fa;
  --brand:#f97316; --brand2:#ea580c; --teal:#0d9488; --violet:#7c3aed; --sky:#0284c7; --ok:#16a34a; --next:#2563eb; }
* { box-sizing: border-box; }
html, body { margin:0; padding:0; font-family: Inter, "Noto Sans", sans-serif; color: var(--ink); -webkit-print-color-adjust: exact; print-color-adjust: exact; }
h1, h2, h3, .num, .big { font-family: Manrope, Inter, "Noto Sans", sans-serif; }
.slide { width:297mm; height:210mm; padding: 13mm 16mm 13mm; position:relative; page-break-after: always; overflow:hidden; background:#fff; }
.slide:last-child { page-break-after: auto; }
.slide.std { display:flex; flex-direction:column; padding-bottom: 17mm; }
.slide.std > .grow { flex:1; display:flex; flex-direction:column; justify-content:center; min-height:0; }
.slide.std > .grow > * { width:100%; }
.slide.tint { background: linear-gradient(180deg, #fff 0%, var(--bg) 100%); }
.kicker { display:flex; align-items:center; gap:2.5mm; font-size:8.5pt; font-weight:700; letter-spacing:1.6pt; text-transform:uppercase; color: var(--brand2); margin-bottom: 2mm; }
.kicker::before { content:""; width:7mm; height:1mm; border-radius:1mm; background: var(--brand); }
h2 { font-size: 23pt; font-weight:800; margin:0 0 2.5mm; letter-spacing:-.4pt; line-height:1.12; }
.lead { font-size: 11.5pt; color: var(--muted); margin: 0 0 6mm; max-width: 230mm; line-height:1.45; }
h3 { font-size: 12pt; font-weight:700; margin: 0 0 1.4mm; }
p, li { font-size: 10.5pt; line-height: 1.45; }
.footer { position:absolute; left:16mm; right:16mm; bottom:6mm; display:flex; align-items:center; justify-content:space-between; font-size:8pt; color:#8a92a6; }
.footer .l { display:flex; align-items:center; gap:2mm; } .footer .logo { width:4.2mm; height:4.2mm; }
.footer b { color: var(--ink); font-weight:700; }
.dark .footer, .bg .footer { color:#9aa4bd; } .dark .footer b, .bg .footer b { color:#fff; }
/* lists */
.pts { list-style:none; margin:0; padding:0; }
.pts li { position:relative; padding-left: 6.5mm; margin-bottom: 3.2mm; font-size: 11pt; }
.pts li::before { content:""; position:absolute; left:0; top:1.55mm; width:2.6mm; height:2.6mm; border-radius:99mm; background: var(--brand); box-shadow: 0 0 0 .9mm rgb(249 115 22 / .18); }
.pts.sm li { font-size: 9.9pt; margin-bottom: 2.2mm; }
/* layouts */
.row { display:grid; gap: 8mm; align-items:start; }
.r-text-shot { grid-template-columns: 76mm 1fr; }
.r-shot-text { grid-template-columns: 1fr 74mm; }
.two { display:grid; grid-template-columns: 1fr 1fr; gap: 7mm; }
.three { display:grid; grid-template-columns: repeat(3, 1fr); gap: 6mm; }
.four { display:grid; grid-template-columns: repeat(4, 1fr); gap: 5mm; }
.cap { font-size: 9.4pt; color: var(--muted); margin: 2.2mm 0 0; line-height:1.35; } .cap b { color: var(--ink); }
/* browser frame */
.win { border-radius: 3mm; overflow:hidden; background:#fff; box-shadow: 0 5mm 14mm rgb(11 18 32 / .16), 0 0 0 .25mm rgb(11 18 32 / .10); }
.win .bar { height: 5.6mm; background: linear-gradient(#f3f4f8, #e9ebf1); display:flex; align-items:center; gap: 1.3mm; padding: 0 2.8mm; border-bottom: .25mm solid #dde1ea; }
.win .bar i { width: 1.9mm; height: 1.9mm; border-radius: 99mm; display:block; }
.win .bar i:nth-child(1){background:#ff5f57} .win .bar i:nth-child(2){background:#febc2e} .win .bar i:nth-child(3){background:#28c840}
.win .bar span { margin-left: 3mm; flex:1; max-width: 95mm; height: 3.4mm; border-radius: 99mm; background:#fff; font-size: 6pt; color:#7b8296; display:flex; align-items:center; padding: 0 2.5mm; font-family: "JetBrains Mono", monospace; white-space:nowrap; overflow:hidden; }
.win img { display:block; width:100%; object-fit: cover; object-position: top left; }
.dark .win { box-shadow: 0 6mm 18mm rgb(0 0 0 / .45), 0 0 0 .25mm rgb(255 255 255 / .10); }
.dark .win .bar { background: linear-gradient(#1c2540, #151d33); border-bottom-color:#263152; } .dark .win .bar span { background:#0b1220; color:#8f9bb8; }
/* phone frame */
.phone { width: 50mm; padding: 1.8mm; border-radius: 7mm; background: #0b1220; box-shadow: 0 5mm 14mm rgb(11 18 32 / .28); }
.phone img { display:block; width:100%; height: 100mm; object-fit: cover; object-position: top; border-radius: 5.4mm; }
/* cards */
.card { border: .3mm solid var(--line); border-radius: 3.5mm; padding: 5.5mm 6mm; background:#fff; box-shadow: 0 1.5mm 5mm rgb(11 18 32 / .05); }
.card p { margin: 0; font-size: 10.2pt; color: #3b4357; line-height:1.42; }
.card .ic { width: 7.5mm; height: 7.5mm; color: var(--brand2); background: rgb(249 115 22 / .10); border-radius: 2.4mm; padding: 1.4mm; margin-bottom: 2.6mm; }
.card.v .ic { color: var(--violet); background: rgb(124 58 237 / .10); } .card.t .ic { color: var(--teal); background: rgb(13 148 136 / .10); } .card.s .ic { color: var(--sky); background: rgb(2 132 199 / .10); }
.dark .card { background: rgb(255 255 255 / .05); border-color: rgb(255 255 255 / .12); } .dark .card p { color:#c4cbe0; } .dark .card h3 { color:#fff; }
/* status pills */
.st { display:inline-flex; align-items:center; gap:1mm; font-size: 7.2pt; font-weight:700; letter-spacing:.4pt; text-transform: uppercase; padding: .7mm 2.2mm; border-radius: 99mm; vertical-align: middle; }
.st.built { color:#166534; background:#dcfce7; } .st.next { color:#1e40af; background:#dbeafe; } .st.designed { color:#5b21b6; background:#ede9fe; }
.chips { display:flex; flex-wrap:wrap; gap: 1.6mm; margin-top: 3mm; }
.chip { font-size: 8pt; font-weight:600; padding: 1mm 2.6mm; border-radius: 99mm; background: var(--bg); border: .25mm solid var(--line); color:#39415a; }
.dark .chip { background: rgb(255 255 255 / .07); border-color: rgb(255 255 255 / .14); color:#dbe1f0; }
/* dark slides */
.dark { background: radial-gradient(120mm 90mm at 85% 10%, rgb(249 115 22 / .28), transparent 70%),
  radial-gradient(140mm 110mm at 10% 100%, rgb(124 58 237 / .30), transparent 70%), var(--navy); color:#fff; }
.dark .lead { color:#b8c1d9; } .dark h2 { color:#fff; } .dark .kicker { color:#fdba74; } .dark p, .dark li { color:#d5dbeb; }
.grid-bg::after { content:""; position:absolute; inset:0; pointer-events:none;
  background-image: linear-gradient(rgb(255 255 255 / .035) .3mm, transparent .3mm), linear-gradient(90deg, rgb(255 255 255 / .035) .3mm, transparent .3mm);
  background-size: 12mm 12mm; }
/* section divider */
.divider .inner { position:relative; z-index:1; height:100%; display:flex; flex-direction:column; justify-content:center; padding-left: 6mm; }
.divider .num { font-size: 120pt; font-weight:800; line-height:.9; color: transparent; -webkit-text-stroke: .6mm rgb(253 186 116 / .85); letter-spacing:-4pt; }
.divider h1 { font-size: 38pt; font-weight:800; margin: 6mm 0 3mm; letter-spacing:-.6pt; max-width: 220mm; line-height:1.08; }
.divider .sub { font-size: 14pt; color:#c4cbe0; max-width: 200mm; line-height:1.45; }
.divider .pages { margin-top: 12mm; display:flex; gap: 2mm; flex-wrap:wrap; max-width: 240mm; }
/* cover & photo slides */
.bg { background-size: cover; background-position: center; color:#fff; padding:0; }
.bg .shade { position:absolute; inset:0; background: linear-gradient(90deg, rgb(5 9 20 / .92) 0%, rgb(5 9 20 / .70) 50%, rgb(5 9 20 / .10) 100%); }
.bg .inner { position:relative; height:100%; padding: 20mm 22mm 18mm; display:flex; flex-direction:column; justify-content:center; max-width: 190mm; }
.bg h1 { font-size: 54pt; font-weight:800; margin:0; letter-spacing:-1.2pt; line-height:1; }
.bg .tag { font-size: 19pt; font-weight:700; margin: 5mm 0 5mm; color:#fdba74; line-height:1.25; font-family: Manrope, Inter, sans-serif; }
.bg .sub { font-size: 12.5pt; line-height:1.5; color:#dbe1f0; }
.bg .meta { margin-top: 12mm; font-size: 10pt; color:#aab4cc; line-height:1.6; }
.bg .kicker { color:#7dd3fc; } .bg .kicker::before { background:#7dd3fc; }
.edition { display:inline-flex; gap:2mm; align-items:center; font-size: 8.5pt; font-weight:700; letter-spacing:1.4pt; text-transform:uppercase; color:#fff;
  background: rgb(249 115 22 / .9); padding: 1.4mm 3.5mm; border-radius: 99mm; align-self:flex-start; margin-bottom: 7mm; }
.links { display:flex; gap: 4mm; margin-top: 9mm; align-items:center; }
.links .label { font-size: 9.5pt; color:#cbd5e1; margin-right: 1mm; }
.icon-link { display:inline-flex; align-items:center; justify-content:center; gap: 1.5mm; height: 12mm; min-width: 12mm; padding: 0 3.5mm; border-radius: 99mm; background: rgb(255 255 255 / .14); border: .3mm solid rgb(255 255 255 / .45); color:#fff; text-decoration:none; font-size: 9pt; font-weight:700; }
.icon-link .ic { width: 6mm; height: 6mm; }
.memlogo { position:absolute; right: 22mm; top: 50%; width: 92mm; height: 92mm; transform: translateY(-50%); opacity: .30; }
/* agenda */
.agenda { display:grid; grid-template-columns: 1fr 1fr 1fr; gap: 4.5mm 7mm; margin-top: 4mm; }
.agenda div { display:flex; gap: 4mm; align-items:flex-start; padding: 4mm 4.5mm; border-radius: 3.5mm; background: rgb(255 255 255 / .05); border: .3mm solid rgb(255 255 255 / .10); }
.agenda .n { font-family: Manrope, sans-serif; font-weight:800; font-size: 20pt; color: var(--brand); line-height:1; min-width: 11mm; }
.agenda h3 { color:#fff; font-size: 11.5pt; margin-bottom: 1mm; } .agenda p { margin:0; font-size: 8.8pt; color:#aab4cc; line-height:1.38; }
/* stats */
.stats { display:grid; grid-template-columns: repeat(4, 1fr); gap: 5mm; }
.stat { border-radius: 4mm; padding: 7mm 6mm 6mm; min-height: 46mm; box-shadow: 0 1.5mm 5mm rgb(11 18 32 / .05); background:#fff; border: .3mm solid var(--line); position:relative; overflow:hidden; }
.stat::after { content:""; position:absolute; left:0; top:0; bottom:0; width: 1.3mm; background: var(--c, var(--brand)); }
.stat .big { font-size: 32pt; font-weight:800; letter-spacing:-.8pt; color: var(--c, var(--brand2)); line-height:1.05; }
.stat h3 { font-size: 10.5pt; margin: 1.5mm 0 1mm; } .stat p { margin:0; font-size: 9.4pt; color: var(--muted); line-height:1.38; }
/* code */
.code { font-family: "JetBrains Mono", monospace; font-size: 7.9pt; line-height: 1.55; background: #0b1220; color:#d6deef; border-radius: 3.5mm; padding: 4.5mm 5mm; white-space: pre; box-shadow: 0 5mm 14mm rgb(11 18 32 / .22); }
.code .k { color:#f9a8d4; } .code .a { color:#fdba74; } .code .s { color:#86efac; } .code .c { color:#64748b; } .code .m { color:#7dd3fc; }
/* flags */
.flags { display:grid; grid-template-columns: repeat(3, 1fr); gap: 2mm 4mm; margin-top: 4mm; }
.flags span { display:flex; align-items:center; gap: 2.2mm; font-size: 9.6pt; }
.flags img { width: 6.5mm; height: 4.4mm; border-radius: .6mm; box-shadow: 0 0 0 .25mm rgb(15 23 42 / .15); object-fit: cover; }
.note { font-size: 8.8pt; color: var(--muted); margin-top: 3mm; }
.diagram svg { width: 100%; height: auto; display:block; }
.try { margin-top: 7mm; padding: 6mm 8mm; border-radius: 4mm; background: var(--navy); color:#fff; display:flex; justify-content:space-between; align-items:center;
  background-image: radial-gradient(80mm 40mm at 90% 0%, rgb(249 115 22 / .45), transparent 70%); }
.try b { font-size: 15pt; font-family: Manrope, sans-serif; } .try span { font-size: 10pt; color:#c4cbe0; }
.mempage { display:flex; flex-direction:column; align-items:center; justify-content:center; height: 176mm; }
.mempage img { width: 100%; max-height: 166mm; object-fit: contain; border-radius: 2.5mm; box-shadow: 0 5mm 14mm rgb(11 18 32 / .16); }
.mempage .cap { align-self: flex-start; }
.duo-mmd img { width: 100%; height: 56mm; object-fit: cover; object-position: top left; border-radius: 2.5mm; box-shadow: 0 3mm 10mm rgb(11 18 32 / .14); margin-top: 2mm; }
.road .card { min-height: 0; } .road h3 { display:flex; align-items:center; gap: 2mm; }
.vs { display:grid; grid-template-columns: 1fr 1fr; gap: 6mm; }
"""

# ---------------------------------------------------------------------------------------------
# Building blocks


class Deck:
    def __init__(self, lang):
        self.lang = lang
        self.slides = []

    def t(self, x):
        return x[self.lang] if isinstance(x, dict) else x

    def img(self, name, common=False):
        return f"img/{'common' if common else self.lang}/{name}.jpg"

    def win(self, name, path="", h=None, common=False, pos="top left", host=HOST):
        style = f' style="height:{h}mm;object-position:{pos}"' if h else ""
        return (f'<div class="win"><div class="bar"><i></i><i></i><i></i><span>{e(host + path)}</span></div>'
                f'<img src="{self.img(name, common)}" alt=""{style}></div>')

    def phone(self, name, h=100):
        return f'<div class="phone"><img src="{self.img(name)}" alt="" style="height:{h}mm"></div>'

    def pts(self, items, sm=False):
        return f'<ul class="pts{" sm" if sm else ""}">' + "".join(f"<li>{e(self.t(x))}</li>" for x in items) + "</ul>"

    def head(self, sec, title, lead=None):
        k = self.t(SEC[sec][1]) if isinstance(sec, str) and sec in SEC else self.t(sec)
        out = f'<div class="kicker">{e(k)}</div><h2>{e(self.t(title))}</h2>'
        return out + (f'<p class="lead">{e(self.t(lead))}</p>' if lead else "") + "<!--/head-->"

    def status(self, kind):
        return f'<span class="st {kind}">{e(self.t(W[kind]))}</span>'

    def chips(self, items):
        return '<div class="chips">' + "".join(f'<span class="chip">{e(self.t(c))}</span>' for c in items) + "</div>"

    def card(self, ic, h, p, tone=""):
        return f'<div class="card {tone}">{icon(ic)}<h3>{e(self.t(h))}</h3><p>{e(self.t(p))}</p></div>'

    def add(self, body, cls="", sec=""):
        self.slides.append((cls, body, sec))

    def raw(self, html_):
        self.slides.append(("__raw__", html_, ""))

    def render(self):
        n = len(self.slides)
        out = []
        for i, (cls, body, sec) in enumerate(self.slides, 1):
            if cls == "__raw__":
                out.append(body.replace("{PAGE}", f"{i:02d} / {n:02d}"))
                continue
            label = self.t(SEC[sec][1]) if sec in SEC else ""
            foot = (f'<div class="footer"><span class="l">{LOGO}<b>MediStore</b>{" · " + e(label) if label else ""}</span>'
                    f"<span>{i:02d} / {n:02d}</span></div>")
            if "<!--/head-->" in body:
                top, rest = body.split("<!--/head-->", 1)
                body = f'<div class="top">{top}</div><div class="grow">{rest}</div>'
                cls += " std"
            out.append(f'<section class="slide {cls}">{body}{foot}</section>')
        return "".join(out)


def bg_slide(d, img, inner, extra=""):
    d.raw(f"""<section class="slide bg" style="background-image:url('img/common/{img}')"><div class="shade"></div>{extra}
<div class="inner">{inner}</div><div class="footer"><span class="l">{LOGO}<b>MediStore</b> · {e(d.t(W['footer']))}</span><span>{{PAGE}}</span></div></section>""")


def divider(d, sec, pages):
    n, title, sub = SEC[sec]
    chips = "".join(f'<span class="chip">{e(d.t(p))}</span>' for p in pages)
    d.add(f"""<div class="inner"><div class="num">{n:02d}</div><h1>{e(d.t(title))}</h1><div class="sub">{e(d.t(sub))}</div>
<div class="pages">{chips}</div></div>""", "dark grid-bg divider", sec)


# ---------------------------------------------------------------------------------------------
# Diagrams (inline SVG, text in the slide's language)


def svg_box(x, y, w, h, title, sub="", fill="#fff", stroke="#d8dce6", tc="#0f172a", sc="#5b6478", r=3, dash=False, ts=4.2, ss=3.1):
    d = ' stroke-dasharray="2 1.4"' if dash else ""
    s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width=".45"{d}/>'
    cy = y + h / 2 + (-1.6 if sub else 1.4)
    s += f'<text x="{x + w / 2}" y="{cy}" text-anchor="middle" font-size="{ts}" font-weight="700" fill="{tc}" font-family="Inter">{e(title)}</text>'
    if sub:
        s += f'<text x="{x + w / 2}" y="{cy + ss + 1.6}" text-anchor="middle" font-size="{ss}" fill="{sc}" font-family="Inter">{e(sub)}</text>'
    return s


def arrow(x1, y1, x2, y2, c="#94a3b8", dash=False):
    d = ' stroke-dasharray="1.6 1.2"' if dash else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width=".55" marker-end="url(#ah)"{d}/>'


DEFS = '<defs><marker id="ah" viewBox="0 0 6 6" refX="5" refY="3" markerWidth="5" markerHeight="5" orient="auto-start-reverse"><path d="M0 0L6 3L0 6z" fill="#94a3b8"/></marker></defs>'


def architecture(d):
    t = d.t
    s = [f'<svg viewBox="0 0 265 128" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    # clients
    clients = [(t(L("Browser", "Браузер")), "Phoenix LiveView", ""),
               (t(L("Crew phone", "Телефон екіпажу")), t(L("same screens, GPS", "ті самі екрани, GPS")), ""),
               ("MEM Mini App", t(L("offline, encrypted", "офлайн, шифрування")), "d"),
               (t(L("Other systems", "Інші системи")), "JSON:API · OpenAPI", "")]
    for i, (a, b, flag) in enumerate(clients):
        x = 8 + i * 64
        s.append(svg_box(x, 2, 58, 15, a, b, fill="#fff7ed" if not flag else "#f5f3ff", stroke="#fdba74" if not flag else "#c4b5fd", dash=bool(flag)))
        s.append(arrow(x + 29, 17.5, x + 29, 26))
    # BEAM node
    s.append('<rect x="4" y="27" width="257" height="58" rx="4" fill="#0b1220"/>')
    s.append(f'<text x="9" y="34" font-size="3.6" font-weight="700" fill="#fdba74" font-family="Inter" letter-spacing=".4">{e(t(L("ONE BEAM NODE (ELIXIR / ERLANG OTP 29) — ADD NODES TO SCALE OUT", "ОДИН ВУЗОЛ BEAM (ELIXIR / ERLANG OTP 29) — ДОДАЙТЕ ВУЗЛИ ДЛЯ МАСШТАБУВАННЯ")))}</text>')
    mods = [("Phoenix LiveView", t(L("real-time screens, PubSub", "екрани наживо, PubSub")), "#1e293b"),
            ("Ash Framework", t(L("16 domains · 67 resources · policies", "16 доменів · 67 ресурсів · політики")), "#1e293b"),
            ("GoRules ZEN", t(L("rulezenex · Rust NIF · 11 graphs", "rulezenex · Rust NIF · 11 графів")), "#1e293b"),
            ("Oban", t(L("jobs & schedules in PostgreSQL", "завдання й розклади в PostgreSQL")), "#1e293b"),
            (t(L("Events outbox", "Вихідні події")), "CloudEvents 1.0", "#1e293b"),
            ("GS1 · Rust", t(L("DataMatrix element strings", "рядки GS1 з DataMatrix")), "#1e293b")]
    for i, (a, b, f) in enumerate(mods):
        col, row_ = i % 3, i // 3
        s.append(svg_box(9 + col * 84, 38 + row_ * 23, 79, 19, a, b, fill=f, stroke="#334155", tc="#fff", sc="#9fb0cc"))
    # data & outside
    s.append(arrow(60, 85.5, 60, 95))
    s.append(arrow(150, 85.5, 150, 95, dash=True))
    s.append(arrow(225, 85.5, 225, 95, dash=True))
    s.append(svg_box(8, 96, 104, 26, "PostgreSQL 19 + PostGIS", t(L("ledger · stock · positions · jobs · outbox", "журнал · залишки · позиції · завдання · події")), fill="#ecfeff", stroke="#67e8f9"))
    s.append(svg_box(118, 96, 64, 26, "RabbitMQ", t(L("events → MediMilDoc, dispatch", "події → MediMilDoc, диспетчерська")), fill="#eff6ff", stroke="#93c5fd", dash=True))
    s.append(svg_box(188, 96, 69, 26, "mem-botd", t(L("MEM messages ↔ Ash actions", "повідомлення MEM ↔ дії Ash")), fill="#f5f3ff", stroke="#c4b5fd", dash=True))
    s.append("</svg>")
    return "".join(s)


def scale_path(d):
    t = d.t
    s = [f'<svg viewBox="0 0 265 92" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    stages = [
        (t(L("Today: one server", "Сьогодні: один сервер")), t(L("staging runs everything on 1 vCPU, 1.9 GB", "staging — усе на 1 vCPU, 1,9 ГБ")), 1),
        (t(L("A cluster", "Кластер")), t(L("several nodes behind nginx, one database", "кілька вузлів за nginx, одна база")), 3),
        (t(L("Regions", "Регіони")), t(L("nodes per region, events between them", "вузли в регіонах, події між ними")), 6),
    ]
    for i, (a, b, n) in enumerate(stages):
        x = 4 + i * 89
        s.append(f'<rect x="{x}" y="4" width="80" height="84" rx="4" fill="{["#fff7ed", "#f5f3ff", "#ecfeff"][i]}" stroke="{["#fdba74", "#c4b5fd", "#67e8f9"][i]}" stroke-width=".45"/>')
        s.append(f'<text x="{x + 40}" y="13" text-anchor="middle" font-size="4.6" font-weight="800" fill="#0f172a" font-family="Manrope">{e(a)}</text>')
        s.append(f'<text x="{x + 40}" y="19" text-anchor="middle" font-size="3" fill="#5b6478" font-family="Inter">{e(b)}</text>')
        for k in range(n):
            cx = x + 40 + (k % 3 - (min(n, 3) - 1) / 2) * 20
            cy = 36 + (k // 3) * 20
            s.append(f'<rect x="{cx - 8}" y="{cy - 6}" width="16" height="12" rx="2" fill="#0b1220"/>'
                     f'<text x="{cx}" y="{cy + 1.3}" text-anchor="middle" font-size="3" fill="#fdba74" font-weight="700" font-family="Inter">BEAM</text>')
        if n > 1:
            for k in range(min(n, 3) - 1):
                cx = x + 40 + (k - (min(n, 3) - 1) / 2) * 20
                s.append(f'<line x1="{cx + 8}" y1="36" x2="{cx + 12}" y2="36" stroke="#7c3aed" stroke-width=".6"/>')
        s.append(f'<rect x="{x + 18}" y="{72}" width="44" height="10" rx="2" fill="#fff" stroke="#67e8f9" stroke-width=".45"/>'
                 f'<text x="{x + 40}" y="78.2" text-anchor="middle" font-size="3" font-weight="700" fill="#0f172a" font-family="Inter">PostgreSQL{" ×2" if i == 2 else ""}</text>')
        if i < 2:
            s.append(arrow(x + 81, 46, x + 88, 46, c="#f97316"))
    s.append("</svg>")
    return "".join(s)


def pipeline(d, steps, colors=None, h=26):
    n = len(steps)
    w = 265 / n
    s = [f'<svg viewBox="0 0 265 {h + 2}" xmlns="http://www.w3.org/2000/svg">']
    for i, (a, b) in enumerate(steps):
        x = i * w
        c = (colors or ["#0b1220"])[i % len(colors or ["#0b1220"])]
        pts = f"{x + 1},{1} {x + w - 4},{1} {x + w + 1},{1 + h / 2} {x + w - 4},{1 + h} {x + 1},{1 + h} {x + 6},{1 + h / 2}" if i else \
              f"{x + 1},{1} {x + w - 4},{1} {x + w + 1},{1 + h / 2} {x + w - 4},{1 + h} {x + 1},{1 + h}"
        s.append(f'<polygon points="{pts}" fill="{c}"/>')
        s.append(f'<text x="{x + w / 2 + 1}" y="{1 + h / 2 - 1}" text-anchor="middle" font-size="3.7" font-weight="700" fill="#fff" font-family="Inter">{e(a)}</text>')
        s.append(f'<text x="{x + w / 2 + 1}" y="{1 + h / 2 + 4.2}" text-anchor="middle" font-size="2.8" fill="#cbd5e1" font-family="Inter">{e(b)}</text>')
    s.append("</svg>")
    return "".join(s)


def mem_flow(d):
    t = d.t
    s = [f'<svg viewBox="0 0 265 70" xmlns="http://www.w3.org/2000/svg">{DEFS}']
    s.append(svg_box(2, 8, 58, 34, t(L("Crew phone", "Телефон екіпажу")), t(L("MEM Mini App · scans DataMatrix", "міні-застосунок MEM · DataMatrix")), fill="#f5f3ff", stroke="#c4b5fd"))
    chans = [t(L("mobile data", "мобільний інтернет")), "Wi-Fi / LAN", "Bluetooth", t(L("courier phones", "телефони-кур’єри")), "QR"]
    for i, c in enumerate(chans):
        s.append(f'<rect x="76" y="{2 + i * 9.4}" width="52" height="7.4" rx="3.7" fill="#fff" stroke="#c4b5fd" stroke-width=".4"/>'
                 f'<text x="102" y="{7 + i * 9.4}" text-anchor="middle" font-size="3.1" fill="#4c1d95" font-family="Inter" font-weight="600">{e(c)}</text>')
    s.append(arrow(61, 25, 74, 25, c="#7c3aed"))
    s.append(arrow(129, 25, 142, 25, c="#7c3aed"))
    s.append(svg_box(143, 8, 50, 34, "mem-botd", t(L("beside MediStore, loopback", "поруч із MediStore, loopback")), fill="#0b1220", stroke="#0b1220", tc="#fff", sc="#9fb0cc"))
    s.append(arrow(194, 25, 207, 25, c="#7c3aed"))
    s.append(svg_box(208, 8, 55, 34, "MediStore", t(L("same Ash actions & policies", "ті самі дії й політики Ash")), fill="#fff7ed", stroke="#fdba74"))
    s.append(f'<text x="102" y="56" text-anchor="middle" font-size="3.2" fill="#5b6478" font-family="Inter">{e(t(L("end-to-end encrypted · store and forward · 1 hour – 30 days", "наскрізне шифрування · зберегти й переслати · від 1 години до 30 днів")))}</text>')
    s.append(f'<text x="235" y="56" text-anchor="middle" font-size="3.2" fill="#5b6478" font-family="Inter">{e(t(L("idempotent on UUIDv7", "ідемпотентно за UUIDv7")))}</text>')
    s.append("</svg>")
    return "".join(s)


# ---------------------------------------------------------------------------------------------
# The deck


def build(lang):
    d = Deck(lang)
    t = d.t

    # 1 · cover
    bg_slide(d, "first.jpg", f"""<div class="edition">{e(t(L("Third edition · release 0.1.0", "Третє видання · реліз 0.1.0")))}</div>
<h1>MediStore</h1><div class="tag">{e(t(L("Medical logistics for emergency services", "Медична логістика для екстрених служб")))}</div>
<div class="sub">{e(t(L("Warehouse, fleet readiness, equipment, reports and business rules in one live system — built on Erlang/BEAM for reliability and scale.",
                       "Склад, готовність автопарку, обладнання, звіти й бізнес-правила в одній живій системі — на Erlang/BEAM, заради надійності й масштабу.")))}</div>
<div class="meta">{e(t(L("Part of the MediMilDoc product family", "Частина продуктової лінійки MediMilDoc")))} · {e(HOST)}<br>{e(t(L("November 2026", "Листопад 2026")))}</div>""")

    # 2 · agenda
    ag = "".join(f'<div><span class="n">{i + 1:02d}</span><span><h3>{e(t(ti))}</h3><p>{e(t(su))}</p></span></div>'
                 for i, (_, ti, su) in enumerate(SECTIONS))
    d.add(f"""<div class="kicker">{e(t(L("Contents", "Зміст")))}</div><h2>{e(t(L("What is inside", "Що всередині")))}</h2>
<div class="agenda">{ag}</div>""", "dark grid-bg")

    # 3 · problem
    probs = [("box", L("Stock is everywhere", "Залишки всюди"), L("Central stores, substations, pharmacies, dozens of vehicles and field points — each with its own medicines, devices and consumables.", "Центральні склади, підстанції, аптеки, десятки автомобілів і польових пунктів — у кожного свої ліки, вироби та витратні матеріали.")),
             ("truck", L("Readiness is a guess", "Готовність — навмання"), L("Is AMB-7 complete, in date and free of recalled lots right now? Today the answer is a paper checklist from the morning shift.", "Чи укомплектована AMB-7, чи все в терміні, чи немає відкликаних серій — саме зараз? Сьогодні відповідь — паперовий чек-лист ранкової зміни.")),
             ("clock", L("Recalls and expiry", "Відкликання і терміни"), L("A recalled lot must leave every vehicle at once; expiring stock should go back to the base first (FEFO), not be found expired on a call.", "Відкликану серію треба негайно зняти з усіх автомобілів; те, що скоро спливає, має першим повернутися на базу (FEFO), а не знайтися простроченим на виклику.")),
             ("pin", L("Where is it?", "Де воно?"), L("Dispatch needs the nearest vehicle that actually carries what the patient needs, not just the nearest vehicle.", "Диспетчеру потрібен найближчий автомобіль, який справді має те, що потрібно пацієнту, а не просто найближчий."))]
    d.add(d.head(L("The challenge", "Виклик"), L("An ambulance is a warehouse on wheels", "Автомобіль швидкої — це склад на колесах"),
                 L("Medical supply in the field fails at the seams between stores, vehicles, people and paper. MediStore closes them with one ledger and live rules.",
                   "Медичне забезпечення в полі ламається на стиках між складами, автомобілями, людьми й папером. MediStore закриває їх одним журналом і живими правилами."))
          + '<div class="two" style="gap:6mm">' + "".join(d.card(i, h, p) for i, h, p in probs) + "</div>", "tint")

    # 4 · numbers
    stats = [("16 · 67", L("Ash domains · resources", "домени · ресурси Ash"), L("Business logic declared once: data, actions, policies, API.", "Бізнес-логіка описана один раз: дані, дії, політики, API."), "#ea580c"),
             ("11", L("decision graphs", "графів рішень"), L("Readiness of vehicles and approval routes — GoRules ZEN, edited on screen.", "Готовність автомобілів і маршрути погоджень — GoRules ZEN, редагуються на екрані."), "#7c3aed"),
             ("5 · 10", L("reports · chart forms", "звітів · форм графіків"), L("Each person picks the chart form per device; print, CSV, schedules.", "Кожен обирає форму графіка для свого пристрою; друк, CSV, розклад."), "#0284c7"),
             ("15", L("interface languages", "мов інтерфейсу"), L("Including right-to-left Yiddish; a new language is a translation.", "Зокрема їдиш справа наліво; нова мова — це лише переклад."), "#0d9488"),
             ("68 500+", L("reference codes", "довідкових кодів"), L("GPC, EMDN, NATO, CPV / ДК 021, ATC and the Ukrainian medicines register.", "GPC, EMDN, НАТО, CPV / ДК 021, АТХ і Державний реєстр лікарських засобів."), "#ea580c"),
             ("327", L("automated tests", "автоматичних тестів"), L("Plus browser tests on desktop and phone; Dialyzer, Credo, no warnings.", "Плюс браузерні тести на комп’ютері й телефоні; Dialyzer, Credo, без попереджень."), "#16a34a"),
             ("1 vCPU", L("runs the whole stack", "тягне весь стек"), L("Staging: app, PostGIS, jobs and reports on 1 vCPU and 1.9 GB of memory.", "Staging: застосунок, PostGIS, завдання й звіти на 1 vCPU і 1,9 ГБ пам’яті."), "#7c3aed"),
             ("0.1.0", L("first release", "перший реліз"), L("Tagged, built and deployed by CI/CD on GitHub Actions; image on ghcr.io.", "Тег, збірка й розгортання через CI/CD на GitHub Actions; образ на ghcr.io."), "#0284c7")]
    d.add(d.head(L("At a glance", "Коротко"), L("One system, in numbers", "Одна система в цифрах"))
          + '<div class="stats">' + "".join(f'<div class="stat" style="--c:{c}"><div class="big">{e(n)}</div><h3>{e(t(h))}</h3><p>{e(t(p))}</p></div>' for n, h, p, c in stats) + "</div>", "tint")

    # ── 01 Warehouse
    divider(d, "warehouse", [L("Stock explorer", "Огляд залишків"), L("Receiving by scan", "Приймання скануванням"), L("Ledger & approvals", "Журнал і погодження"),
                             L("Requests board", "Дошка заявок"), L("Catalogue designer", "Конструктор каталогу"), L("Places", "Місця")])
    d.add(d.head("warehouse", L("Stock: every place, lot and expiry in one view", "Залишки: кожне місце, серія й термін в одному вікні"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("A tree of bases, stores, pharmacies and vehicles with live totals; pick a branch, see its lines.", "Дерево баз, складів, аптек і автомобілів з підсумками наживо; оберіть гілку — бачите її рядки."),
              L("Quick filters: expired, expiring within 30 days, quarantine, blocked, reserved.", "Швидкі фільтри: прострочене, спливає за 30 днів, карантин, заблоковане, зарезервоване."),
              L("Actions on the line: release, block, move, issue, write off — each one a ledger entry.", "Дії в рядку: випустити, заблокувати, перемістити, видати, списати — кожна дія є записом у журналі."),
              L("Stock is derived from the append-only ledger, never typed — it can be rebuilt at any time.", "Залишки виводяться з журналу, у який лише додають, і ніколи не вводяться вручну — їх можна перебудувати будь-коли."),
              L("Columns, filters and export to Excel / CSV on a fast grid of thousands of lines.", "Колонки, фільтри й експорт в Excel / CSV на швидкій таблиці з тисяч рядків.")])
          + d.chips([L("32,877 units", "32 877 одиниць"), L("798 lines", "798 рядків"), "FEFO", "GS1"]) + f'</div>{d.win("stock", "/")}</div>', sec="warehouse")
    d.add(d.head("warehouse", L("Receiving by scan", "Приймання скануванням"))
          + f'<div class="row r-shot-text">{d.win("receive", "/receive")}<div>' + d.pts([
              L("Scan the pack: a whole GS1 DataMatrix fills in GTIN, lot, expiry and serial number at once.", "Скануйте упаковку: повний GS1 DataMatrix одразу заповнює GTIN, серію, термін і серійний номер."),
              L("The category decides how goods are tracked — by lot and expiry, by serial number, or by quantity — and the server enforces it.", "Категорія визначає облік — за серією й терміном, за серійним номером або за кількістю, — і сервер це перевіряє."),
              L("Scanning the same packaging again adds the next serial; a serial already in stock is refused.", "Повторне сканування додає наступний серійний номер; номер, що вже на залишку, відхиляється."),
              L("Receipt fields — packaging intact, temperature on arrival — are kept with the movement.", "Поля приймання — упаковка ціла, температура при надходженні — зберігаються з рухом."),
              L("New stock lands in quarantine until a responsible person releases it.", "Нове надходження стоїть на карантині, доки відповідальна особа його не випустить.")]) + "</div></div>", sec="warehouse")
    d.add(d.head("warehouse", L("A ledger that never forgets — and approvals where risk is", "Журнал, що нічого не забуває, — і погодження там, де ризик"),
                 L("Every receipt, release, transfer, issue and write-off is an entry with who, when and why. A mistake is corrected by a reverse entry, never edited.",
                   "Кожне надходження, випуск, переміщення, видача й списання — запис: хто, коли й чому. Помилку виправляють зворотним записом, а не редагуванням."))
          + f'<div class="two"><div>{d.win("movements", "/movements")}<p class="cap"><b>{e(t(L("Movements", "Рух")))}</b> — {e(t(L("append-only, filtered by place and kind; corrections linked to the original.", "лише додавання, фільтри за місцем і видом; виправлення пов’язані з оригіналом.")))}</p></div>'
            f'<div>{d.win("request", "/requests/…")}<p class="cap"><b>{e(t(L("A request", "Заявка")))}</b> — {e(t(L("release from quarantine waits for the GDP responsible person; approve or reject with a comment.", "випуск з карантину чекає уповноважену особу (GDP); погодити чи відхилити з коментарем.")))}</p></div></div>', sec="warehouse")
    d.add(d.head("warehouse", L("Requests on a board", "Заявки на дошці"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("Write-offs, releases and moves are requested first, and enter the ledger only when approved and executed.", "Списання, випуски й переміщення спершу подаються як заявки й потрапляють у журнал лише після погодження й виконання."),
              L("Who approves is decided by a business rule: the GDP responsible person, the inventory accountant, the custodian of controlled substances, a shift supervisor for large issues.", "Хто погоджує, вирішує бізнес-правило: уповноважена особа GDP, бухгалтер з обліку запасів, відповідальний за контрольовані речовини, керівник зміни для великих видач."),
              L("A list for the office, a Kanban board for the shift — the server makes every move, with the same policies.", "Список для офісу, Kanban-дошка для зміни — кожен крок робить сервер, з тими самими політиками."),
              L("Separation of duties: one person cannot both ask for and approve the same thing.", "Розподіл обов’язків: одна людина не може водночас подати й погодити ту саму заявку.")])
          + f'</div>{d.win("requests-board", "/requests?view=board")}</div>', sec="warehouse")
    d.add(d.head("warehouse", L("A catalogue you design, not program", "Каталог, який налаштовують, а не програмують"),
                 L("Categories carry their own fields: types, units, lists, required flags — inherited down the tree, versioned as drafts and published.",
                   "Категорії мають власні поля: типи, одиниці, списки, обов’язковість — успадковуються вниз по дереву, мають версії-чернетки й публікуються."))
          + f'<div class="two"><div>{d.win("design", "/catalogue/design")}<p class="cap"><b>{e(t(L("Category designer", "Конструктор категорій")))}</b> — {e(t(L("7 attribute types, form preview, GS1 GPC brick attributes offered for the category.", "7 типів атрибутів, попередній перегляд форми, атрибути «цеглин» GS1 GPC для категорії.")))}</p></div>'
            f'<div>{d.win("catalogue", "/catalogue")}<p class="cap"><b>{e(t(L("Catalogue", "Каталог")))}</b> — {e(t(L("one search box: name, GTIN, NSN, register number, ATC, EMDN; photos and documents.", "один пошук: назва, GTIN, NSN, номер реєстру, АТХ, EMDN; фото й документи.")))}</p></div></div>', sec="warehouse")
    d.add(d.head("warehouse", L("Places: from a base to a shelf in an ambulance", "Місця: від бази до полиці в автомобілі"))
          + f'<div class="row r-shot-text">{d.win("locations", "/locations")}<div>' + d.pts([
              L("Sites, stores, rooms, racks, shelves, pharmacies, vehicles and field points in one tree.", "Об’єкти, склади, кімнати, стелажі, полиці, аптеки, автомобілі й польові пункти в одному дереві."),
              L("Each place may carry its GS1 GLN; pharmacies holding controlled substances are marked.", "Кожне місце може мати GS1 GLN; аптеки з контрольованими речовинами позначено."),
              L("Search, collapse, add inside, open the stock of any branch in one click.", "Пошук, згортання, додавання всередину, залишки будь-якої гілки — одним кліком."),
              L("Vehicles are places too: what is on board is stock like any other.", "Автомобілі — теж місця: те, що на борту, — це такі самі залишки.")]) + "</div></div>", sec="warehouse")

    # ── 02 Fleet
    divider(d, "fleet", [L("Fleet map", "Мапа автопарку"), L("Why not ready", "Чому не готова"), L("Restock plan", "План поповнення"), L("Nearest vehicle", "Найближчий автомобіль"), L("Kit templates", "Шаблони укладок")])
    d.add(d.head("fleet", L("Fleet readiness at a glance", "Готовність автопарку з першого погляду"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("Every vehicle on a map of Ukraine (OpenStreetMap), coloured by readiness.", "Кожен автомобіль на мапі України (OpenStreetMap), колір — за готовністю."),
              L("Ready · needs attention · not ready · out of service — counted at the top.", "Готовий · потребує уваги · не готовий · поза строєм — підсумки вгорі."),
              L("Readiness is judged by business rules against the vehicle's kit template (EN 1789 types A, B, C), its crew, its equipment and its last position.", "Готовність оцінюють бізнес-правила за шаблоном укладки (EN 1789, типи A, B, C), екіпажем, обладнанням і останньою позицією."),
              L("Positions and stock changes arrive live over WebSocket — no reloads.", "Позиції та зміни залишків надходять наживо через WebSocket — без перезавантажень.")])
          + f'</div>{d.win("fleet", "/fleet")}</div>', sec="fleet")
    d.add(d.head("fleet", L("Why a vehicle is not ready — and the fix", "Чому автомобіль не готовий — і як це виправити"))
          + f'<div class="two"><div>{d.win("vehicle", "/fleet/AMB-7")}<p class="cap">{e(t(L("The rules say why: a mandatory item below minimum, blocked units on board, expiry within 30 days, crew incomplete, no recent position.", "Правила кажуть чому: обов’язкова позиція нижче мінімуму, заблоковане на борту, термін до 30 днів, неповний екіпаж, немає свіжої позиції.")))}</p></div>'
            f'<div>{d.win("vehicle-plan", "/fleet/AMB-7")}<p class="cap">{e(t(L("One click plans the restock at the base: take recalled and expiring units off, load clean lots first-expiry-first-out; one more records it in the ledger.", "Один клік — план поповнення на базі: зняти відкликане й те, що спливає, завантажити чисті серії за FEFO; ще один — запис у журнал.")))}</p></div></div>', sec="fleet")
    d.add(d.head("fleet", L("The nearest vehicle that carries what is needed", "Найближчий автомобіль, у якого є потрібне"))
          + f'<div class="row r-shot-text">{d.win("fleet-nearest", "/fleet")}<div>' + d.pts([
              L("Click the incident on the map and choose an item: vehicles in service that hold it, nearest first, with units on board.", "Клацніть місце події й оберіть позицію: автомобілі на лінії, які її мають, — від найближчого, з кількістю на борту."),
              L("PostgreSQL + PostGIS from day one: every GPS fix is stored, spatial queries run in the database.", "PostgreSQL + PostGIS з першого дня: кожна GPS-позиція зберігається, просторові запити виконує база."),
              L("GPS from trackers through the API, or from the crew's phone with one tap.", "GPS — від трекерів через API або з телефона екіпажу одним дотиком.")]) + "</div></div>", sec="fleet")
    d.add(d.head("fleet", L("Kit templates: the standard every vehicle is measured against", "Шаблони укладок: стандарт, за яким міряють кожен автомобіль"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("A template per ambulance type (EN 1789 B — emergency, C — mobile intensive care): minimum, par level, mandatory or optional.", "Шаблон для кожного типу швидкої (EN 1789 B — екстрена, C — мобільна реанімація): мінімум, норма, обов’язково чи ні."),
              L("Below minimum blocks the vehicle; below par asks the base to replenish.", "Нижче мінімуму — автомобіль заблоковано; нижче норми — база має поповнити."),
              L("The same template drives the restock plan and the crew's check on the phone.", "Той самий шаблон керує планом поповнення й перевіркою екіпажу на телефоні.")])
          + f'</div>{d.win("kits", "/kits")}</div>', sec="fleet")

    # ── 03 Equipment
    divider(d, "equipment", [L("Units", "Одиниці"), L("Lifecycle", "Життєвий цикл"), L("Work orders", "Наряди"), L("IEC 62353 tests", "Перевірки IEC 62353")])
    d.add(d.head("equipment", L("Every device has a life story", "Кожен пристрій має власну історію"),
                 L("Units are created by serial receipts; where they are follows the ledger. Work orders drive their status and maintenance clock.",
                   "Одиниці створюються під час приймання за серійним номером; їхнє місце веде журнал. Наряди керують статусом і графіком ТО."))
          + f'<div class="two"><div>{d.win("unit", "/units/…")}<p class="cap"><b>{e(t(L("A unit", "Одиниця")))}</b> — {e(t(L("serial, inventory number, GIAI, VIN, plate, mileage; what is fitted in it; lifecycle after ISO 55000.", "серійний та інвентарний номер, GIAI, VIN, держномер, пробіг; що встановлено; життєвий цикл за ISO 55000.")))}</p></div>'
            f'<div>{d.win("work-order", "/maintenance/…")}<p class="cap"><b>{e(t(L("A work order", "Наряд")))}</b> — {e(t(L("EN 13306 kinds; IEC 62353 safety test with measured values, instrument and its calibration; a failed test keeps the unit out of service.", "види за EN 13306; перевірка безпеки IEC 62353 з вимірами, приладом і його калібруванням; непройдена перевірка лишає одиницю поза роботою.")))}</p></div></div>'
          + d.chips(["ISO 55000", "EN 13306", "IEC 62353", L("spare parts from stock", "запчастини зі складу"), L("due-not-planned list", "список «строк настав, не заплановано»")]), sec="equipment")

    # ── 04 Reports
    divider(d, "reports", [L("Five reports", "П’ять звітів"), L("Ten chart forms", "Десять форм графіків"), L("Snapshots", "Знімки"), L("Print · CSV · schedule", "Друк · CSV · розклад"), L("Dark & phone", "Темна тема й телефон")])
    d.add(d.head("reports", L("Reports people actually read", "Звіти, які справді читають"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("Expiry horizon — what expires each week, by place, and what is already past date.", "Горизонт термінів — що спливає щотижня, за місцями, і що вже прострочене."),
              L("Consumption — units issued per week and how many days the stock lasts.", "Витрати — видано за тиждень і на скільки днів вистачить залишку."),
              L("Stock by category, stock on any past date, stock over time — from daily snapshots that are remade when a back-dated movement arrives.", "Залишки за категоріями, на будь-яку дату, у динаміці — з щоденних знімків, що перераховуються, коли приходить рух заднім числом."),
              L("Each person chooses the chart form per kind of device; print with paper charts, CSV, scheduled runs kept with the report.", "Кожен обирає форму графіка для свого пристрою; друк з паперовими графіками, CSV, запуски за розкладом зберігаються зі звітом.")])
          + d.chips(["ECharts", L("heat map", "теплова карта"), L("stacked bars", "стовпці з накопиченням"), "treemap", "sunburst", L("lines · area", "лінії · області")])
          + f'</div>{d.win("reports", "/reports")}</div>', sec="reports")
    d.add(d.head("reports", L("Same data, the chart that tells it best", "Ті самі дані — графік, який розповідає їх найкраще"))
          + f'<div class="two" style="gap:6mm 7mm">'
            f'<div>{d.win("report-expiry", "/reports/expiry", h=58)}<p class="cap"><b>{e(t(L("Expiry horizon", "Горизонт термінів")))}</b> · {e(t(L("stacked bars by place", "стовпці за місцями")))}</p></div>'
            f'<div>{d.win("report-stock-on", "/reports/stock_on", h=58)}<p class="cap"><b>{e(t(L("Stock on a date", "Залишки на дату")))}</b> · {e(t(L("available, quarantine, blocked", "доступно, карантин, заблоковано")))}</p></div>'
            f'<div>{d.win("report-categories", "/reports/categories", h=58, pos="top center")}<p class="cap"><b>{e(t(L("Stock by category", "Залишки за категоріями")))}</b> · sunburst</p></div>'
            f'<div>{d.win("dark-report", "/reports/categories", h=58)}<p class="cap"><b>{e(t(L("Dark theme", "Темна тема")))}</b> · treemap</p></div></div>', sec="reports")
    d.add(d.head("reports", L("On every screen — in the office and in the ambulance", "На кожному екрані — в офісі й у машині"),
                 L("The same LiveView pages adapt to the phone; the crew sees its vehicle, requests and reports without installing anything.",
                   "Ті самі сторінки LiveView підлаштовуються під телефон; екіпаж бачить свій автомобіль, заявки й звіти без жодного встановлення."))
          + f'<div style="display:grid;grid-template-columns:50mm 50mm 50mm 1fr;gap:7mm;align-items:start">{d.phone("phone", 104)}{d.phone("phone-requests", 104)}{d.phone("phone-report", 104)}'
            f'<div>{d.win("dark-fleet", "/fleet", h=74)}<p class="cap"><b>{e(t(L("Light, dark or as the system", "Світла, темна чи як у системі")))}</b> — {e(t(L("chosen per person.", "кожен обирає сам.")))}</p></div></div>', sec="reports")

    # ── 05 Automation
    divider(d, "automation", [L("Scheduler", "Планувальник"), L("Timeline", "Часова шкала"), L("Rules map", "Мапа правил"), L("JDM editor", "Редактор JDM"), L("Try a rule", "Спробувати правило")])
    d.add(d.head("automation", L("The scheduler: background work you can see", "Планувальник: фонова робота, яку видно"))
          + f'<div class="two"><div>{d.win("scheduler", "/settings/jobs")}<p class="cap"><b>{e(t(L("Job kinds", "Види завдань")))}</b> — {e(t(L("register sync, daily stock snapshot, scheduled reports; run now or change the schedule (daily, weekly, cron).", "синхронізація реєстру, щоденний знімок залишків, звіти за розкладом; запустити зараз або змінити розклад (щодня, щотижня, cron).")))}</p></div>'
            f'<div>{d.win("scheduler-timeline", "/settings/jobs")}<p class="cap"><b>{e(t(L("Timeline", "Часова шкала")))}</b> — {e(t(L("a Gantt view of done, cancelled and planned runs; queues and roles. Nothing external runs unless switched on.", "діаграма Ганта виконаних, скасованих і запланованих запусків; черги й ролі. Нічого зовнішнього не запускається без увімкнення.")))}</p></div></div>', sec="automation")
    d.add(d.head("automation", L("Business rules in plain words", "Бізнес-правила простими словами"),
                 L("Every rule is a card people can read, and a map of how it decides. Rules block or warn; a trial runs it on a real vehicle's facts without saving anything.",
                   "Кожне правило — картка, яку можна прочитати, і мапа того, як воно вирішує. Правила блокують або попереджають; пробний запуск на фактах реального автомобіля нічого не зберігає."))
          + f'<div class="two"><div>{d.win("rules", "/rules")}<p class="cap"><b>{e(t(L("Rules", "Правила")))}</b> — {e(t(L("“Is the vehicle ready to go out?” and “Who approves a request?”", "«Чи готовий автомобіль до виїзду?» і «Хто погоджує заявку?»")))}</p></div>'
            f'<div>{d.win("rule-map-approval", "/rules/request_approval")}<p class="cap"><b>{e(t(L("Rule map", "Мапа правила")))}</b> — {e(t(L("facts → decision table → roles → answer, each step with its reason.", "факти → таблиця рішень → ролі → відповідь, кожен крок зі своєю причиною.")))}</p></div></div>', sec="automation")
    d.add(d.head("automation", L("GoRules JDM Editor, inside MediStore", "Редактор GoRules JDM — всередині MediStore"))
          + f'<div class="row r-shot-text">{d.win("rule-editor", "/rules/request_approval/edit")}<div>' + d.pts([
              L("The rule owner edits decision tables, expressions and switches in the open-source JDM editor — no developer, no deploy.", "Власник правила редагує таблиці рішень, вирази й перемикачі у відкритому редакторі JDM — без розробника й без розгортання."),
              L("Each save is a new version with a note: checked before it is accepted, tested on sample input, kept with an audit trail.", "Кожне збереження — нова версія з приміткою: перевіряється до прийняття, тестується на прикладі, зберігається з журналом аудиту."),
              L("Evaluated by the GoRules ZEN engine in Rust through rulezenex — inside the BEAM node, in microseconds, no extra service.", "Обчислюється рушієм GoRules ZEN на Rust через rulezenex — всередині вузла BEAM, за мікросекунди, без окремого сервісу.")])
          + d.chips(["JDM", "rulezenex", "Rust NIF", L("versions", "версії"), L("audit", "аудит")]) + "</div></div>", sec="automation")

    # ── 06 Admin
    divider(d, "admin", [L("System settings", "Системні налаштування"), L("Personal profile", "Особистий профіль"), L("Roles", "Ролі"), L("Reference data", "Довідники"), L("15 languages", "15 мов"), "OpenAPI"])
    d.add(d.head("admin", L("Configured, not customised", "Налаштовується, а не переписується"),
                 L("What differs between organisations and people is a setting — modules, defaults, pages, form modes, widgets per device.",
                   "Те, чим відрізняються організації й люди, — це налаштування: модулі, типові значення, сторінки, режими форм, віджети для пристрою."))
          + f'<div class="three">'
            f'<div>{d.win("settings", "/settings", h=64)}<p class="cap"><b>{e(t(L("System", "Система")))}</b> — {e(t(L("organisation, default language, expiry warning, how forms open, modules on and off.", "організація, мова за замовчуванням, попередження про термін, як відкриваються форми, модулі.")))}</p></div>'
            f'<div>{d.win("profile", "/settings/me", h=64)}<p class="cap"><b>{e(t(L("Profile", "Профіль")))}</b> — {e(t(L("language, theme, side menu, form mode per page; pages a person does not use are hidden.", "мова, тема, бічне меню, режим форм для кожної сторінки; непотрібні сторінки приховано.")))}</p></div>'
            f'<div>{d.win("accounts", "/accounts", h=64)}<p class="cap"><b>{e(t(L("Accounts and roles", "Облікові записи й ролі")))}</b> — {e(t(L("several roles per person, capabilities per role, separation of duties, Google sign-in.", "кілька ролей на людину, можливості ролей, розподіл обов’язків, вхід через Google.")))}</p></div></div>'
          + d.chips([L("administrator rights withheld by an environment file", "права адміністратора обмежуються файлом середовища"), L("policies on every action", "політики на кожній дії"), L("photos stripped of GPS and camera data", "фото без GPS і даних камери")]), sec="admin")
    d.add(d.head("admin", L("Reference data that ships with the system", "Довідники, що постачаються з системою"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("GS1 GPC (6,463 codes, 10,188 brick attributes in 8 languages), EMDN v2026 (8,516), NATO supply classes (714), CPV / ДК 021 (9,458).", "GS1 GPC (6 463 коди, 10 188 атрибутів «цеглин» 8 мовами), EMDN v2026 (8 516), класи постачання НАТО (714), CPV / ДК 021 (9 458)."),
              L("ATC (3,525) and the State Register of Medicinal Products of Ukraine (39,911 authorisations) synced from its public API — incrementally, by hand.", "АТХ (3 525) і Державний реєстр лікарських засобів України (39 911 посвідчень) з публічного API — інкрементно, вручну."),
              L("Codes are checked against the loaded lists; names are shown in forms and pickers.", "Коди перевіряються за завантаженими списками; назви видно у формах і довідниках."),
              L("Look up any code by number or words.", "Пошук будь-якого коду за номером або словами.")])
          + f'</div>{d.win("reference", "/settings/reference")}</div>', sec="admin")
    flags = "".join(f'<span><img src="img/flags/{c}.svg" alt="">{e(n)}</span>' for c, n in LANGS)
    d.add(d.head("admin", L("Fifteen languages, one system", "П’ятнадцять мов — одна система"))
          + f'<div class="row r-text-shot"><div>' + d.pts([
              L("Every screen, form, message and error in 15 languages; each person chooses theirs, the browser's language by default.", "Кожен екран, форма, повідомлення й помилка — 15 мовами; кожен обирає свою, за замовчуванням — мова браузера."),
              L("Yiddish turns the whole interface right to left — grids, trees and menus included.", "Їдиш перевертає весь інтерфейс справа наліво — разом із таблицями, деревами й меню."),
              L("Adding a language is a translation, not a rebuild.", "Нова мова — це переклад, а не переробка.")], sm=True)
          + f'<div class="flags">{flags}</div><p class="note">{e(t(L("Translations of the newest languages are being reviewed by native speakers.", "Переклади найновіших мов перевіряють носії мов.")))}</p>'
          + f'</div>{d.win("rtl", "/?locale=yi", common=True, h=104)}</div>', sec="admin")
    d.add(d.head("admin", L("Open by design: every resource has an API", "Відкрита за задумом: кожен ресурс має API"))
          + f'<div class="row r-shot-text">{d.win("api", "/api/json/swaggerui", common=True, h=118, host="localhost:4010")}<div>' + d.pts([
              L("JSON:API with an OpenAPI 3 description, generated from the same Ash resources the screens use — never out of date.", "JSON:API з описом OpenAPI 3, згенерований з тих самих ресурсів Ash, що й екрани, — завжди актуальний."),
              L("Bearer tokens; the same policies as in the interface.", "Bearer-токени; ті самі політики, що й в інтерфейсі."),
              L("Typed RPC for the interface widgets (TypeScript generated by Ash).", "Типізований RPC для віджетів інтерфейсу (TypeScript генерує Ash)."),
              L("Every change also becomes a CloudEvent for other systems.", "Кожна зміна стає також подією CloudEvent для інших систем.")]) + "</div></div>", sec="admin")

    # ── 07 Technology
    divider(d, "tech", [L("Architecture", "Архітектура"), "Erlang/BEAM", L("Scaling path", "Шлях масштабування"), "Ash + LiveView", "Oban + RabbitMQ", "CI/CD"])
    d.add(d.head("tech", L("Architecture: one runtime, few moving parts", "Архітектура: одне середовище, мало рухомих частин"),
                 L("Screens, business logic, rules, jobs and events live in one BEAM node beside PostgreSQL. Dashed: designed, next to build.",
                   "Екрани, бізнес-логіка, правила, завдання й події живуть в одному вузлі BEAM поруч із PostgreSQL. Пунктиром — спроєктовано, на черзі."))
          + f'<div class="diagram">{architecture(d)}</div>', sec="tech")
    beam = [("cpu", L("Millions of light processes", "Мільйони легких процесів"), L("Each request, LiveView page, job and vehicle stream is its own process of a few kilobytes; the limit here is 1,048,576 and we use 700.", "Кожен запит, сторінка LiveView, завдання й потік автомобіля — окремий процес у кілька кілобайтів; ліміт тут 1 048 576, використовуємо 700."), ""),
            ("bolt", L("Fair on every core", "Справедливо на кожному ядрі"), L("Preemptive schedulers on all CPU cores: one heavy report never freezes the screens of others.", "Витіснювальні планувальники на всіх ядрах: важкий звіт ніколи не заморожує чужі екрани."), "v"),
            ("shield", L("Heals itself", "Самовідновлення"), L("Supervisors restart a failed part in milliseconds; the rest keeps running — “let it crash”.", "Супервізори перезапускають збійну частину за мілісекунди; решта працює далі — «let it crash»."), "t"),
            ("nodes", L("Distribution built in", "Розподіленість вбудована"), L("Nodes join into a cluster; PubSub carries live updates between them — no extra broker for the screens.", "Вузли об’єднуються в кластер; PubSub переносить оновлення між ними — без окремого брокера для екранів."), "s")]
    d.add(d.head("tech", L("Why Erlang/BEAM: built for systems that must not stop", "Чому Erlang/BEAM: для систем, які не можна зупиняти"),
                 L("Born at Ericsson for telephone switches; today it carries WhatsApp, Discord and payment systems. The same virtual machine runs MediStore.",
                   "Створена в Ericsson для телефонних комутаторів; сьогодні на ній WhatsApp, Discord і платіжні системи. Та сама віртуальна машина запускає MediStore."))
          + f'<div class="row" style="grid-template-columns: 1fr 96mm;align-items:center"><div class="two" style="gap:5mm">' + "".join(d.card(*b[:3], b[3]) for b in beam) + '</div>'
            f'<div>{d.win("beam", "/dev/dashboard", common=True, h=66, pos="top right", host="localhost:4010")}<p class="cap"><b>{e(t(L("A running MediStore node", "Працюючий вузол MediStore")))}</b> — {e(t(L("Phoenix LiveDashboard: OTP 29, 700 processes, 213 MB in total.", "Phoenix LiveDashboard: OTP 29, 700 процесів, 213 МБ загалом.")))}</p></div></div>', sec="tech")
    d.add(d.head("tech", L("A scaling path without a rewrite", "Шлях масштабування без переписування"),
                 L("The same release grows from one small server to a cluster and to regions: more nodes, not a different architecture.",
                   "Той самий реліз росте від одного малого сервера до кластера й регіонів: більше вузлів, а не інша архітектура."))
          + f'<div class="diagram">{scale_path(d)}</div><div class="three" style="margin-top:5mm">'
          + d.card("layers", L("Stateless web, state in PostgreSQL", "Веб без стану, стан у PostgreSQL"), L("Any node serves any person; the ledger, stock, jobs and outbox are transactional in one database, with replicas for reports.", "Будь-який вузол обслуговує будь-кого; журнал, залишки, завдання й події — транзакційно в одній базі, репліки — для звітів."))
          + d.card("clock", L("Jobs spread by themselves", "Завдання розподіляються самі"), L("Oban nodes share queues through the database: add a node and it takes work; a job is never run twice at once.", "Вузли Oban ділять черги через базу: додайте вузол — і він бере роботу; завдання ніколи не виконується двічі одночасно."), "v")
          + d.card("globe", L("Regions exchange events", "Регіони обмінюються подіями"), L("Bases in different regions keep working when links fail and exchange CloudEvents through RabbitMQ when they return.", "Бази в різних регіонах працюють і без зв’язку та обмінюються CloudEvents через RabbitMQ, коли він повертається."), "t")
          + "</div>", sec="tech")
    code = ('<span class="c"># lib/medistore/requests/request.ex — the real code</span>\n'
            '<span class="k">state_machine do</span>\n'
            '  <span class="m">initial_states</span>([<span class="a">:submitted</span>, <span class="a">:approved</span>])\n'
            '  <span class="k">transitions do</span>\n'
            '    <span class="m">transition</span>(<span class="a">:approve</span>, from: <span class="a">:submitted</span>, to: [<span class="a">:submitted</span>, <span class="a">:approved</span>])\n'
            '    <span class="m">transition</span>(<span class="a">:reject</span>,  from: <span class="a">:submitted</span>, to: <span class="a">:rejected</span>)\n'
            '    <span class="m">transition</span>(<span class="a">:execute</span>, from: <span class="a">:approved</span>,  to: <span class="a">:executed</span>)\n'
            '  <span class="k">end</span>\n<span class="k">end</span>\n\n'
            '<span class="k">policies do</span>\n'
            '  <span class="m">policy</span> action(<span class="a">:submit</span>) <span class="k">do</span>\n'
            '    authorize_if {ActorCan, capability: <span class="a">:request</span>}\n'
            '  <span class="k">end</span>\n'
            '  <span class="m">policy</span> action([<span class="a">:approve</span>, <span class="a">:reject</span>]) <span class="k">do</span>\n'
            '    authorize_if CurrentApprover\n'
            '  <span class="k">end</span>\n<span class="k">end</span>')
    d.add(d.head("tech", L("Ash Framework + Phoenix LiveView: business logic declared once", "Ash Framework + Phoenix LiveView: бізнес-логіка описана один раз"))
          + f'<div class="row" style="grid-template-columns: 112mm 1fr"><div><div class="code">{code}</div></div><div>' + d.pts([
              L("Ash: a resource declares its data, actions, state machine and policies — and from that come the tables, the JSON:API with OpenAPI, TypeScript types, forms and authorisation everywhere.", "Ash: ресурс описує дані, дії, машину станів і політики — і з цього виходять таблиці, JSON:API з OpenAPI, типи TypeScript, форми й авторизація всюди."),
              L("One rule, one place: the screen, the API and a future MEM button call the same action with the same checks.", "Одне правило — одне місце: екран, API і майбутня кнопка в MEM викликають ту саму дію з тими самими перевірками."),
              L("LiveView: screens rendered on the server and kept live over a WebSocket — no separate front-end application to build, secure and keep in step.", "LiveView: екрани формуються на сервері й оновлюються наживо через WebSocket — без окремого фронтенду, який треба збирати, захищати й синхронізувати."),
              L("Rich widgets where they pay: SVAR grid and Gantt, React Flow rule maps, ECharts, JDM editor — islands inside LiveView.", "Багаті віджети там, де вони окупаються: таблиця й Гант SVAR, мапи правил React Flow, ECharts, редактор JDM — острівці всередині LiveView.")], sm=True)
          + "</div></div>", sec="tech")
    d.add(d.head("tech", L("Oban and RabbitMQ: work that is never lost", "Oban і RabbitMQ: робота, що не губиться"))
          + '<div class="vs">'
          + f'<div class="card v">{icon("clock")}<h3>Oban {d.status("built")}</h3>' + d.pts([
              L("Jobs live in PostgreSQL and are written in the same transaction as the business change: no change without its job, no job without its change.", "Завдання живуть у PostgreSQL і записуються в тій самій транзакції, що й бізнес-зміна: немає зміни без завдання і завдання без зміни."),
              L("Retries with back-off, uniqueness, queues with limits, pruning of old jobs; survives restarts and deploys.", "Повтори з паузами, унікальність, черги з лімітами, очищення старих завдань; переживає перезапуски й розгортання."),
              L("Schedules are data, changed on the scheduler screen — not code.", "Розклади — це дані, що змінюються на екрані планувальника, а не код.")], sm=True) + "</div>"
          + f'<div class="card s">{icon("layers")}<h3>RabbitMQ {d.status("next")}</h3>' + d.pts([
              L("Every change is written as a CloudEvents 1.0 event to an outbox in the same transaction — already built.", "Кожна зміна записується як подія CloudEvents 1.0 у вихідну чергу в тій самій транзакції — це вже працює."),
              L("A publisher delivers them to a RabbitMQ topic exchange, the product family's contract shared with MediMilDoc.", "Публікатор доставляє їх у topic exchange RabbitMQ — контракт продуктової лінійки, спільний з MediMilDoc."),
              L("Declared event types only; ids are UUIDv7, so consumers (dispatch, accounting, MediMilDoc) process each once.", "Лише оголошені типи подій; ідентифікатори UUIDv7, тож споживачі (диспетчерська, бухгалтерія, MediMilDoc) обробляють кожну один раз.")], sm=True) + "</div></div>", sec="tech")
    d.add(d.head("tech", L("Quality and delivery: every change goes through the same gate", "Якість і постачання: кожна зміна проходить ту саму перевірку"))
          + '<div class="diagram">' + pipeline(d, [
              (t(L("Push / pull request", "Push / pull request")), "GitHub"),
              (t(L("Quality gate", "Перевірка якості")), t(L("format · warnings · Credo", "формат · попередження · Credo"))),
              (t(L("327 tests", "327 тестів")), "PostGIS · " + t(L("browser", "браузер"))),
              ("Dialyzer", t(L("types · translations", "типи · переклади"))),
              (t(L("Tag vX.Y.Z", "Тег vX.Y.Z")), t(L("image → ghcr.io", "образ → ghcr.io"))),
              (t(L("Release + staging", "Реліз + staging")), t(L("deployed automatically", "розгортання автоматично"))),
          ], ["#0b1220", "#1e293b", "#334155", "#5b21b6", "#c2410c", "#16a34a"]) + "</div>"
          + '<div class="three" style="margin-top:7mm">'
          + d.card("code", L("One command per job", "Одна команда на дію"), L("make start, stop, rebuild, deploy, release — for dev, staging and production; rebuilds work offline.", "make start, stop, rebuild, deploy, release — для dev, staging і production; перебудова працює офлайн."))
          + d.card("shield", L("Integrity by design", "Цілісність закладена"), L("Append-only ledger, corrections instead of edits, who-did-what on every entry — after GDP, EU GMP Annex 11 and ALCOA+.", "Журнал лише з додаванням, виправлення замість редагувань, хто-що-коли в кожному записі — за GDP, EU GMP Annex 11 і ALCOA+."), "t")
          + d.card("box", L("Self-hosted", "Власне розгортання"), L("One Docker image; runs on a modest server or in the customer's data centre — the data stays there.", "Один образ Docker; працює на скромному сервері або в дата-центрі замовника — дані залишаються там."), "v")
          + "</div>", sec="tech")

    # ── 08 Messaging
    divider(d, "messaging", ["MEM", L("Offline field app", "Польовий застосунок офлайн"), L("Messenger channels", "Канали месенджерів"), L("Approve from a message", "Погодження з повідомлення"), L("Events", "Події")])
    d.add(d.head("messaging", L("Secure messaging: MediStore where there is no network", "Захищений обмін повідомленнями: MediStore там, де немає зв’язку"),
                 L("The field client is a Mini App inside MEM, our end-to-end encrypted mesh messenger. Requests wait on the phone and travel by any channel that appears.",
                   "Польовий клієнт — міні-застосунок у MEM, нашому mesh-месенджері з наскрізним шифруванням. Запити чекають на телефоні й ідуть будь-яким каналом, що з’явиться."))
          + f'<div class="diagram">{mem_flow(d)}</div><div class="three" style="margin-top:4mm">'
          + f'<div class="card v">{icon("scan")}<h3>{e(t(L("Field Mini App", "Польовий міні-застосунок")))} {d.status("designed")}</h3><p>{e(t(L("Scan a pack's DataMatrix, check a kit, record use on a call, receive at a field point, ask for restock.", "Сканувати DataMatrix упаковки, перевірити укладку, записати використання на виклику, прийняти в полі, попросити поповнення.")))}</p></div>'
          + f'<div class="card v">{icon("msg")}<h3>{e(t(L("Approve from a message", "Погодження з повідомлення")))} {d.status("designed")}</h3><p>{e(t(L("An approval step arrives with action buttons; pressing one calls the same Ash action under the same policies. Waiting too long escalates.", "Крок погодження приходить із кнопками; натискання викликає ту саму дію Ash з тими самими політиками. Задовге очікування — ескалація.")))}</p></div>'
          + f'<div class="card v">{icon("users")}<h3>{e(t(L("Messenger channels", "Канали месенджерів")))} {d.status("designed")}</h3><p>{e(t(L("MEM, Telegram, e-mail and SMS — each optional, switched on globally, per user or per group; delivered by Oban jobs.", "MEM, Telegram, e-mail і SMS — кожен необов’язковий, вмикається глобально, для людини чи групи; доставляють завдання Oban.")))}</p></div>'
          + "</div>", sec="messaging")

    # MEM and MediMilDoc
    mem_links = (f'<span class="label">{e(t(L("Source and presentations", "Код і презентації")))}</span>'
                 f'<a class="icon-link" href="{MEM_REPO}">{icon("code")}</a>'
                 f'<a class="icon-link" href="{MEM_PDF.format(lang="en")}">{icon("doc")}EN</a>'
                 f'<a class="icon-link" href="{MEM_PDF.format(lang="uk")}">{icon("doc")}UK</a>')
    bg_slide(d, "mem-bg.jpg", f"""<div class="kicker">{e(t(L("Product family · integration", "Сімейство продуктів · інтеграція")))}</div><h1>MEM</h1>
<div class="tag">{e(t(L("Mesh messenger", "Mesh-месенджер")))}</div>
<div class="sub">{e(t(L("End-to-end encrypted messages over LAN, Bluetooth, QR, courier phones and a store-and-forward hub; signed Mini Apps. MediStore's field client lives here.",
                       "Повідомлення з наскрізним шифруванням через LAN, Bluetooth, QR, телефони-кур’єри й вузол «зберегти й переслати»; підписані міні-застосунки. Тут живе польовий клієнт MediStore.")))}</div>
<div class="links">{mem_links}</div>""", extra='<img class="memlogo" src="img/common/mem-logo.png" alt="">')
    for pg in (2, 10, 13):
        d.add(f'<div class="mempage"><img src="img/{lang}/mem-{pg}.png" alt=""><p class="cap">{e(t(L("From the MEM presentation", "З презентації MEM")))} · {pg}/18</p></div>', sec="messaging")
    mmd_link = (f'<span class="label">{e(t(L("Source", "Код")))}</span><a class="icon-link" href="{MMD_REPO}">{icon("code")}</a>')
    bg_slide(d, "medimildoc-bg.jpg", f"""<div class="kicker">{e(t(L("Product family · integration", "Сімейство продуктів · інтеграція")))}</div><h1>MediMilDoc</h1>
<div class="tag">{e(t(L("People, units and documents", "Люди, підрозділи й документи")))}</div>
<div class="sub">{e(t(L("People, units, posts and documents live in MediMilDoc; MediStore takes crews and units from it through events and read APIs (FHIR R5) — each product runs on its own.",
                       "Люди, підрозділи, посади й документи ведуться в MediMilDoc; MediStore бере з нього екіпажі й підрозділи через події та API читання (FHIR R5) — кожен продукт працює самостійно.")))}</div>
<div class="links">{mmd_link}</div>""")
    d.add(d.head("messaging", L("MediMilDoc: two applications", "MediMilDoc: два застосунки"))
          + '<div class="two duo-mmd">'
          + f'<div><h3>{e(t(L("The main application (HR Admin)", "Основний застосунок (HR Admin)")))}</h3>' + d.pts([
              L("Personnel and medical records with electronic document flow: a person's file on one page.", "Кадровий і медичний облік з електронним документообігом: особова справа на одній сторінці."),
              L("Reports and orders go from draft through approval and signature to a registry number and PDF.", "Рапорти й накази проходять від проєкту через погодження й підпис до номера в реєстрі та PDF."),
              L("Medical module: vital signs with NEWS2, allergies, medications, procedures, referrals, military medical board.", "Медичний модуль: показники з NEWS2, алергії, препарати, процедури, направлення, ВЛК.")], sm=True)
          + '<img src="img/common/mmd-person-file.png" alt=""></div>'
          + f'<div><h3>{e(t(L("The Google Sheets add-on", "Застосунок для Google Sheets")))}</h3>' + d.pts([
              L("A side panel inside a Google spreadsheet: bulk editing of assignments, personnel and records.", "Бічна панель у Google-таблиці: масове редагування призначень, особового складу й записів."),
              L("The system stays the source of truth: changes are checked and previewed row by row.", "Система лишається джерелом правди: зміни перевіряються й показуються рядок за рядком."),
              L("The same rules and access rights; staffing changes become draft orders.", "Ті самі правила й права доступу; кадрові зміни стають проєктами наказів.")], sm=True)
          + '<img src="img/common/mmd-sheets-check.png" alt=""></div></div>', sec="messaging")

    # ── 09 Roadmap
    divider(d, "road", [L("Standards", "Стандарти"), L("Status", "Стан"), L("Pilot", "Пілот")])
    std = [("GS1", L("GTIN for items, GLN for places, GIAI for assets; whole element strings from DataMatrix and GS1-128.", "GTIN для позицій, GLN для місць, GIAI для активів; повні рядки з DataMatrix і GS1-128.")),
           ("EMDN · GPC · CPV", L("Medical devices (EMDN v2026), retail goods (GS1 GPC, 8 languages), procurement (CPV / ДК 021).", "Медичні вироби (EMDN v2026), товари (GS1 GPC, 8 мов), закупівлі (CPV / ДК 021).")),
           (t(L("ATC + Ukrainian register", "АТХ + реєстр України")), L("ATC codes and ~40,000 marketing authorisations from the State Register's public API.", "Коди АТХ і ~40 000 реєстраційних посвідчень з публічного API Державного реєстру.")),
           (t(L("NATO codification", "Кодифікація НАТО")), L("Supply groups and classes; NATO Stock Numbers checked against them.", "Групи й класи постачання; номенклатурні номери НАТО перевіряються за ними.")),
           ("EN 1789", L("Ambulance types A1, A2, B, C drive kit templates and readiness.", "Типи швидкої A1, A2, B, C визначають шаблони укладок і готовність.")),
           (t(L("Maintenance", "Обслуговування")), L("EN 13306 terms, ISO 55000 lifecycle, IEC 62353 electrical safety tests.", "Терміни EN 13306, життєвий цикл ISO 55000, перевірки електробезпеки IEC 62353.")),
           (t(L("Data integrity", "Цілісність даних")), L("GDP, EU GMP Annex 11, ALCOA+; event model after EPCIS 2.0.", "GDP, EU GMP Annex 11, ALCOA+; модель подій за EPCIS 2.0.")),
           (t(L("Integration", "Інтеграція")), L("CloudEvents 1.0, JSON:API + OpenAPI 3; FHIR R5 read API planned.", "CloudEvents 1.0, JSON:API + OpenAPI 3; API читання FHIR R5 у планах."))]
    d.add(d.head("road", L("Built on industry standards", "Побудовано на галузевих стандартах"),
                 L("Codes from published standards, names in the user's language — so data can be exchanged, checked and audited.",
                   "Коди з опублікованих стандартів, назви мовою користувача — щоб дані можна було обмінювати, перевіряти й аудитувати."))
          + '<div class="four">' + "".join(f'<div class="card"><h3>{e(h)}</h3><p>{e(t(p))}</p></div>' for h, p in std) + "</div>", "tint", sec="road")
    cols = [("built", [L("Stock, receiving by scan, ledger, requests and approvals", "Залишки, приймання скануванням, журнал, заявки й погодження"),
                       L("Catalogue designer, reference data, photos and documents", "Конструктор каталогу, довідники, фото й документи"),
                       L("Fleet map, readiness rules, restock plans, nearest vehicle", "Мапа автопарку, правила готовності, плани поповнення, найближчий автомобіль"),
                       L("Equipment, maintenance, IEC 62353 tests", "Обладнання, ТО, перевірки IEC 62353"),
                       L("Reports, snapshots, schedules; scheduler; rules editor", "Звіти, знімки, розклади; планувальник; редактор правил"),
                       L("15 languages, roles, OpenAPI, CI/CD, release 0.1.0", "15 мов, ролі, OpenAPI, CI/CD, реліз 0.1.0")]),
            ("next", [L("RabbitMQ publisher for the events outbox", "Публікатор RabbitMQ для вихідних подій"),
                      L("Alternative widgets per person and device", "Альтернативні віджети для людини й пристрою"),
                      L("GPS trackers and dispatch integration", "GPS-трекери та інтеграція з диспетчерською"),
                      L("Backups, monitoring, native translation review", "Резервні копії, моніторинг, перевірка перекладів носіями"),
                      L("Infographic dashboards for commanders", "Інфографічні панелі для командирів")]),
            ("designed", [L("Field Mini App in MEM, offline", "Польовий міні-застосунок у MEM, офлайн"),
                          L("Approvals and alerts over MEM, Telegram, e-mail, SMS", "Погодження й сповіщення через MEM, Telegram, e-mail, SMS"),
                          L("Serialised packs and verification (NMVS)", "Серіалізовані упаковки та верифікація (NMVS)"),
                          L("Controlled-substance register with double signature", "Реєстр контрольованих речовин з подвійним підписом"),
                          L("FHIR R5 read API; Keycloak single sign-on", "API читання FHIR R5; єдиний вхід Keycloak")])]
    tones = {"built": "t", "next": "s", "designed": "v"}
    icons_ = {"built": "check", "next": "bolt", "designed": "layers"}
    d.add(d.head("road", L("Where MediStore is today", "Де MediStore сьогодні"))
          + '<div class="three road">' + "".join(
              f'<div class="card {tones[k]}">{icon(icons_[k])}<h3>{d.status(k)}</h3>{d.pts(items, sm=True)}</div>' for k, items in cols) + "</div>", "tint", sec="road")
    partner = [("truck", L("Emergency medical services", "Служби екстреної допомоги"), L("A pilot at one base with its vehicles: kit templates, daily readiness, restocking, maintenance.", "Пілот на одній базі з її автомобілями: шаблони укладок, щоденна готовність, поповнення, ТО."), ""),
               ("nodes", L("Integration partners", "Партнери з інтеграції"), L("GPS trackers, dispatch, pharmacy and distribution systems — through open APIs and events.", "GPS-трекери, диспетчерські, аптечні й дистриб’юторські системи — через відкриті API та події."), "s"),
               ("shield", L("Funders and authorities", "Донори та органи влади"), L("A Ukrainian, standards-based, self-hosted system for medical supply in the field.", "Українська, стандартизована система власного розгортання для медичного забезпечення в полі."), "v")]
    d.add(d.head("road", L("Let's pilot it together", "Запускаймо пілот разом"))
          + '<div class="three">' + "".join(d.card(*p) for p in partner) + "</div>"
          + f'<div class="try"><div><b>{e(t(L("Try the demonstration", "Спробуйте демонстрацію")))}</b><br><span>{e(t(L("Synthetic data only: 26 ambulances at bases across Ukraine, in every state of readiness.", "Лише синтетичні дані: 26 автомобілів на базах по всій Україні, в усіх станах готовності.")))}</span></div><b>{e(HOST)}</b></div>', sec="road")

    # last
    bg_slide(d, "last.jpg", f"""<h1>{e(t(L("Thank you", "Дякуємо")))}</h1><div class="tag">{e(t(L("Let's put MediStore to work in the field.", "Запустімо MediStore в роботу в полі.")))}</div>
<div class="meta"><a href="{URL}" style="color:#fff;text-decoration:none;font-size:15pt;font-weight:700">{e(HOST)}</a></div>""")

    title = t(L("MediStore — medical logistics for emergency services", "MediStore — медична логістика для екстрених служб"))
    return f"""<!doctype html><html lang="{lang}"><head><meta charset="utf-8"><title>{e(title)}</title>{FONTS}
<style>{CSS}</style></head><body>{d.render()}</body></html>"""


if __name__ == "__main__":
    for lang in ("en", "uk"):
        out = HERE / f"medistore-{lang}.html"
        out.write_text(build(lang), encoding="utf-8")
        print("wrote", out)
