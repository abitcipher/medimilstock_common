#!/usr/bin/env python3
"""MediMilStock + MEM + міні-застосунок: покрокова презентація (українською), 1920×1080.

    python3 presentations/mem-mini-app/build.py          # пише deck.html поруч
    node presentations/mem-mini-app/render.js   # PDF + PNG кожного слайда (для відео)
    presentations/mem-mini-app/video.sh                  # коротке відео з PNG

Знімки екрана: img/ph-*.jpg (MEM на Samsung J5, тестовий сервер), img/web-*.jpg (веб, тестовий
сервер, демонстраційні дані). Шрифти Unbounded, Manrope, JetBrains Mono — з Google Fonts.
"""
import json
import pathlib

HERE = pathlib.Path(__file__).parent
SLIDES = []   # (html, video_label or None, seconds)


def slide(body, cls="", label=None, secs=6, chip=None, title=None, sub=None, tone="mms"):
    head = ""
    if title:
        chip_html = f'<div class="chip {tone}">{chip}</div>' if chip else ""
        sub_html = f'<p class="sub">{sub}</p>' if sub else ""
        head = f'<header>{chip_html}<h1>{title}</h1>{sub_html}</header>'
    n = len(SLIDES) + 1
    html = (f'<section class="slide {cls}"><div class="glow g1"></div><div class="glow g2"></div>'
            f'<div class="grid"></div>{head}<div class="body">{body}</div>'
            f'<footer><span class="brand"><b>MediMilStock</b> · MEM · міні-застосунок</span>'
            f'<span class="pg">{n:02d}</span></footer></section>')
    SLIDES.append((html, label, secs))


def phone(img, cap=None, w=360, tone="mem"):
    c = f'<figcaption>{cap}</figcaption>' if cap else ""
    return (f'<figure class="phone {tone}" style="width:{w}px"><div class="bezel">'
            f'<img src="img/ph-{img}.jpg"></div>{c}</figure>')


def browser(img, cap=None, w=1000, url="medimilstock · веб", h=None):
    c = f'<figcaption>{cap}</figcaption>' if cap else ""
    st = f' style="height:{h}px;object-fit:cover;object-position:top left"' if h else ""
    return (f'<figure class="browser" style="width:{w}px"><div class="bar"><i></i><i></i><i></i>'
            f'<span>{url}</span></div><img src="img/{img}.jpg"{st}>{c}</figure>')


def tech(*lines, title="Технічно"):
    items = "".join(f"<li>{l}</li>" for l in lines)
    return f'<div class="tech"><div class="th">⚙ {title}</div><ul>{items}</ul></div>'


def steps(*items, tone="mms"):
    li = "".join(f'<li><span class="n {tone}">{i}</span><div>{t}</div></li>'
                 for i, t in enumerate(items, 1))
    return f'<ol class="steps">{li}</ol>'


def card(title, text, tone="mms", icon=""):
    return f'<div class="card {tone}"><div class="ic">{icon}</div><h3>{title}</h3><p>{text}</p></div>'


NOTE = ('<div class="note">Знімки — з тестового сервера з демонстраційними даними; в інтерфейсі '
        'поки що показано робочу назву «MediStore».</div>')

# ---------------------------------------------------------------------------------------------
# 1. Титул
slide('''
<div class="title-wrap">
  <div class="kicker">Покроковий посібник · грудень 2026</div>
  <div class="big"><span class="t-mms">MediMilStock</span><span class="plus">+</span><span class="t-mem">MEM</span><span class="plus">+</span><span class="t-app">міні-застосунок</span></div>
  <p class="lead">Облік медичного майна від складу до машини екстреної допомоги —
  телефоном, у полі, навіть без інтернету. Як це працює, як складові з’єднані між собою
  і як пройти шлях від першого запуску до щоденної роботи.</p>
  <div class="pills"><span class="pill mms">Склад і облік</span><span class="pill mem">Захищений зв’язок</span><span class="pill app">Екран у телефоні</span></div>
</div>
<div class="title-phones">''' + phone("m-home", w=330, tone="mms") + phone("mem-netmap", w=330, tone="mem") + '''</div>
''', cls="title", label="MediMilStock + MEM + міні-застосунок", secs=6)

# 2. Маршрут
road = [
    ("0", "Як усе пов’язано", "огляд", "mem"),
    ("1", "Увімкнути MEM на сервері", "адміністратор", "mms"),
    ("2", "Поставити MEM на телефон", "кожен працівник", "mem"),
    ("3", "Встановити міні-застосунок", "файл .memext", "app"),
    ("4", "Прив’язати телефон", "одноразовий код", "app"),
    ("5", "Обрати машину чи пункт", "де працює телефон", "mms"),
    ("6", "Сканувати й перевіряти укладку", "камера телефона", "mem"),
    ("7", "Записати рух", "використано · списано · переміщено", "app"),
    ("8", "Поповнення й заявки", "з телефона на склад", "mms"),
    ("9", "Погодження й сповіщення", "рішення в кишені", "mem"),
    ("10", "Контроль на складі", "автопарк · розбіжності · журнал", "app"),
]
cells = "".join(f'<div class="rd {t}"><span class="rn">{n}</span><b>{a}</b><small>{b}</small></div>'
                for n, a, b, t in road)
slide(f'<div class="road">{cells}</div>' + NOTE,
      chip="Маршрут", title="Від першого запуску до щоденної роботи",
      sub="Одинадцять зупинок. Кожна має назву й номер — їх видно на кожному слайді й у відео.",
      label="Маршрут: 11 зупинок", secs=6)

# 3. Три складові
slide('<div class="three">'
      + card("MediMilStock", "Веб-система обліку: склад, залишки, серії й терміни, укладки машин, "
             "заявки й погодження, звіти, журнал руху, який не можна переписати. Працює на сервері "
             "організації.", "mms", "▣")
      + card("MEM", "Захищений месенджер. Доставляє повідомлення будь-яким доступним шляхом: "
             "Bluetooth, Wi-Fi, через інші телефони MEM або через хаб. Усе зашифровано від "
             "телефона до адресата.", "mem", "◎")
      + card("Міні-застосунок", "Маленька програма всередині MEM, підписана й видана "
             "MediMilStock. Показує кнопки й списки, які надсилає сервер; кожна кнопка — запит "
             "до MediMilStock від імені вашого облікового запису.", "app", "◆")
      + '</div>' + tech(
          "MediMilStock: Elixir · Phoenix LiveView · Ash · PostgreSQL 19 + PostGIS; фонові завдання — Oban",
          "MEM: ядро на Rust, застосунок на Flutter (Android 7+), хаб на Elixir",
          "Міні-застосунок: пакет .memext — екран у форматі Remote Flutter Widgets (ui.rfwtxt), "
          "JSON Schema кожної дії й відповіді, картка сервісу, підпис ключем розробника"),
      chip="Етап 0 · огляд", title="Три складові — одна система", tone="mem",
      sub="Кожна робить свою справу; разом вони дають облік прямо в машині.",
      label="Етап 0 · Три складові", secs=7)

# 4. Як з’єднано — архітектура
arch = '''
<svg class="arch" viewBox="0 0 1760 620" xmlns="http://www.w3.org/2000/svg">
 <defs>
  <linearGradient id="gA" x1="0" x2="1"><stop offset="0" stop-color="#A855F7"/><stop offset="1" stop-color="#22E3C4"/></linearGradient>
  <linearGradient id="gB" x1="0" x2="1"><stop offset="0" stop-color="#22E3C4"/><stop offset="1" stop-color="#FF7A1A"/></linearGradient>
  <marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="#E2E8F0"/></marker>
 </defs>
 <!-- phone -->
 <rect x="20" y="70" width="330" height="480" rx="44" fill="#141A33" stroke="url(#gA)" stroke-width="4"/>
 <text x="185" y="125" class="sv-h" fill="#E9D5FF">Телефон</text>
 <rect x="55" y="155" width="260" height="150" rx="22" fill="#2A1950" stroke="#A855F7" stroke-width="2"/>
 <text x="185" y="210" class="sv-b" fill="#F5F3FF">Міні-застосунок</text>
 <text x="185" y="245" class="sv-s" fill="#C4B5FD">екран · кнопки · сканер</text>
 <text x="185" y="275" class="sv-s" fill="#C4B5FD">перевіряє дані за схемою</text>
 <rect x="55" y="330" width="260" height="180" rx="22" fill="#0E3A3A" stroke="#22E3C4" stroke-width="2"/>
 <text x="185" y="385" class="sv-b" fill="#CCFBF1">MEM</text>
 <text x="185" y="420" class="sv-s" fill="#99F6E4">шифрування від краю до краю</text>
 <text x="185" y="450" class="sv-s" fill="#99F6E4">персона для сервісу</text>
 <text x="185" y="480" class="sv-s" fill="#99F6E4">черга, повтори, канали</text>
 <!-- channels -->
 <g class="ch">
  <rect x="470" y="40" width="380" height="96" rx="20" fill="#10233F" stroke="#3B82F6"/>
  <text x="660" y="82" class="sv-b2" fill="#BFDBFE">Bluetooth · Wi-Fi Direct · QR</text><text x="660" y="114" class="sv-s" fill="#93C5FD">P0 — напряму, поруч</text>
  <rect x="470" y="160" width="380" height="96" rx="20" fill="#10233F" stroke="#3B82F6"/>
  <text x="660" y="202" class="sv-b2" fill="#BFDBFE">Локальна мережа Wi-Fi</text><text x="660" y="234" class="sv-s" fill="#93C5FD">P1 — без інтернету</text>
  <rect x="470" y="280" width="380" height="96" rx="20" fill="#10233F" stroke="#3B82F6"/>
  <text x="660" y="322" class="sv-b2" fill="#BFDBFE">Інші телефони MEM</text><text x="660" y="354" class="sv-s" fill="#93C5FD">P3 — «кур’єри» несуть далі</text>
  <rect x="470" y="400" width="380" height="96" rx="20" fill="#10233F" stroke="#60A5FA" stroke-width="3"/>
  <text x="660" y="442" class="sv-b2" fill="#DBEAFE">Хаб MEM</text><text x="660" y="474" class="sv-s" fill="#93C5FD">P2 — зберігає й передає</text>
 </g>
 <path d="M350 300 C 410 300, 410 88, 470 88" stroke="url(#gA)" stroke-width="3" fill="none"/>
 <path d="M350 300 C 410 300, 410 208, 470 208" stroke="url(#gA)" stroke-width="3" fill="none"/>
 <path d="M350 300 C 410 300, 410 328, 470 328" stroke="url(#gA)" stroke-width="3" fill="none"/>
 <path d="M350 300 C 410 300, 410 448, 470 448" stroke="url(#gA)" stroke-width="5" fill="none"/>
 <path d="M850 88 C 930 88, 930 300, 990 300" stroke="url(#gB)" stroke-width="3" fill="none" stroke-dasharray="8 8"/>
 <path d="M850 208 C 930 208, 930 300, 990 300" stroke="url(#gB)" stroke-width="3" fill="none" stroke-dasharray="8 8"/>
 <path d="M850 328 C 930 328, 930 300, 990 300" stroke="url(#gB)" stroke-width="3" fill="none" stroke-dasharray="8 8"/>
 <path d="M850 448 C 930 448, 930 300, 990 300" stroke="url(#gB)" stroke-width="5" fill="none"/>
 <!-- server -->
 <rect x="990" y="40" width="750" height="540" rx="36" fill="#1C1410" stroke="#FF7A1A" stroke-width="3" stroke-dasharray="2 0"/>
 <text x="1365" y="88" class="sv-h" fill="#FED7AA">Сервер організації</text>
 <rect x="1020" y="120" width="300" height="190" rx="22" fill="#0E3A3A" stroke="#22E3C4" stroke-width="2"/>
 <text x="1170" y="175" class="sv-b" fill="#CCFBF1">mem-botd</text>
 <text x="1170" y="210" class="sv-s" fill="#99F6E4">вузол MEM сервісу</text>
 <text x="1170" y="240" class="sv-s" fill="#99F6E4">ключі, канали, хаб</text>
 <text x="1170" y="270" class="sv-s" fill="#99F6E4">профіль = особа сервісу</text>
 <path d="M1320 215 L 1400 215" stroke="#E2E8F0" stroke-width="3" marker-end="url(#ar)"/>
 <path d="M1400 245 L 1320 245" stroke="#E2E8F0" stroke-width="3" marker-end="url(#ar)"/>
 <text x="1362" y="190" class="sv-xs" fill="#CBD5E1">WS</text>
 
 <rect x="1405" y="120" width="310" height="300" rx="22" fill="#3A1A06" stroke="#FF7A1A" stroke-width="2"/>
 <text x="1560" y="170" class="sv-b" fill="#FFEDD5">MediMilStock</text>
 <text x="1560" y="210" class="sv-s" fill="#FDBA74">хто питає → обліковий запис</text>
 <text x="1560" y="242" class="sv-s" fill="#FDBA74">що дозволено ролі</text>
 <text x="1560" y="274" class="sv-s" fill="#FDBA74">запис у журнал руху</text>
 <text x="1560" y="306" class="sv-s" fill="#FDBA74">заявки й погодження</text>
 <text x="1560" y="338" class="sv-s" fill="#FDBA74">відповідь мовою людини</text>
 <text x="1560" y="380" class="sv-xs" fill="#FDBA74">MemBot · MemHandler</text>
 <rect x="1405" y="450" width="310" height="100" rx="22" fill="#221A3A" stroke="#A78BFA" stroke-width="2"/>
 <text x="1560" y="494" class="sv-b2" fill="#EDE9FE">PostgreSQL 19</text>
 <text x="1560" y="526" class="sv-s" fill="#C4B5FD">журнал лише дописується</text>
 <path d="M1560 420 L 1560 448" stroke="#E2E8F0" stroke-width="3" marker-end="url(#ar)"/>
 <rect x="1020" y="350" width="300" height="200" rx="22" fill="#1E293B" stroke="#64748B" stroke-width="2"/>
 <text x="1170" y="400" class="sv-b2" fill="#E2E8F0">Веб-сторінки</text>
 <text x="1170" y="435" class="sv-s" fill="#CBD5E1">склад, автопарк,</text>
 <text x="1170" y="465" class="sv-s" fill="#CBD5E1">заявки, звіти —</text>
 <text x="1170" y="495" class="sv-s" fill="#CBD5E1">у будь-якому браузері</text>
 <path d="M1320 450 L 1403 360" stroke="#E2E8F0" stroke-width="3" marker-end="url(#ar)"/>
</svg>'''
slide(arch + tech(
    "Сервіс не працює з ключами й каналами: усе робить mem-botd, що стоїть поруч і говорить JSON "
    "через локальний WebSocket (лише 127.0.0.1, з токеном). У Docker він ділить мережу з застосунком.",
    "Телефон бачить сервіс за його карткою (memcard0:…), сервіс бачить телефон як «персону» — "
    "64 шістнадцяткові знаки, окремі для кожного сервісу. Номер телефону й контакти сервіс не бачить."),
    chip="Етап 0 · огляд", title="Як складові з’єднані", tone="mem",
    sub="Запит із телефона йде будь-яким доступним шляхом до вузла MEM сервісу, а звідти — до MediMilStock.",
    label="Етап 0 · Як усе з’єднано", secs=8)

# 5. Шлях одного запиту
seq = [
    ("Дотик", "Людина натискає кнопку на екрані міні-застосунку, наприклад «Перевірити укладку».", "app"),
    ("Перевірка", "Телефон звіряє дані з JSON Schema цієї дії. Неправильне нікуди не йде.", "app"),
    ("Шифрування", "MEM шифрує запит для вузла сервісу; відкрити його може лише адресат.", "mem"),
    ("Доставка", "Будь-яким шляхом: поруч, Wi-Fi, іншими телефонами, хабом. Немає зв’язку — чекає в черзі.", "mem"),
    ("Вузол", "mem-botd розшифровує й передає MediMilStock персону й дані.", "mem"),
    ("Облік", "MediMilStock знаходить обліковий запис, перевіряє роль, записує все однією транзакцією.", "mms"),
    ("Відповідь", "Повертає новий стан екрана мовою людини; телефон перевіряє його схемою й показує.", "mms"),
]
blocks = "".join(f'<div class="sq {t}"><span class="sn">{i}</span><b>{a}</b><p>{b}</p></div>'
                 for i, (a, b, t) in enumerate(seq, 1))
slide(f'<div class="seq">{blocks}</div>' + tech(
    "Кожен запит зберігається разом із відповіддю (mem_inbox, 31 день): доставлений двічі — "
    "виконується один раз і отримує ту саму відповідь. Записи мають ключ mem:&lt;id запиту&gt;.",
    "Межі MEM: дані запиту ≤ 16 КіБ, відповідь ≤ 30 КіБ, без дробових чисел, ≤ 8 рівнів вкладеності, "
    "≤ 1024 елементи. Термін життя запиту — від 1 години до 30 днів.",
    "Час руху — коли MediMilStock отримав запит (якщо телефон був поза зв’язком, запит міг чекати на хабі)."),
    chip="Етап 0 · огляд", title="Шлях одного дотику", tone="app",
    sub="Сім кроків від кнопки на телефоні до запису в обліку — і назад.",
    label="Етап 0 · Шлях одного запиту", secs=8)

# 6. Етап 1 — сервер
slide('<div class="two">' + browser("web-settings-mem", w=1040,
      cap="Системні налаштування: модулі «Месенджер MEM» і «Сповіщення MEM», нижче — стан вузла MEM.")
      + '<div class="col">' + steps(
          "Адміністратор відкриває <b>Системні налаштування</b>.",
          "Вмикає модуль <b>«Месенджер MEM: польовий міні-застосунок і повідомлення»</b>.",
          "За потреби — <b>«Сповіщення MEM»</b>: погодження й рішення на прив’язані телефони.",
          "Перевіряє блок <b>«Вузол MEM»</b>: «Удано» означає, що сервер на зв’язку.",
          "Кожна людина може вимкнути MEM для себе в <b>Моїх налаштуваннях</b>.")
      + tech("Docker Compose: профіль mem запускає mem-botd поруч із застосунком (network_mode: service:app).",
             "Профіль вузла (том mem_profile) — це особа сервісу: <b>резервна копія обов’язкова</b>. "
             "Новий профіль = новий пакет і перевстановлення в усіх.",
             "Вимкнено MEM — кожен запит одразу отримує відповідь mem_off.") + '</div></div>',
      chip="Етап 1", title="Увімкнути MEM на сервері", tone="mms",
      sub="Один раз для всієї організації. Робить адміністратор.",
      label="Етап 1 · Увімкнути MEM на сервері", secs=7)

# 7. Етап 2 — MEM на телефоні
slide('<div class="two rev"><div class="col">' + steps(
          "Встановіть MEM на телефон з Android 7 або новішим (APK від організації).",
          "Створіть профіль: MEM видає вам ключ — ніякого номера телефону чи пошти.",
          "<b>Налаштування → Експериментальне → Міні-застосунки</b>: увімкніть.",
          "За бажання: <b>Налаштування → Вигляд → Мова → Українська</b>.",
          "Подивіться <b>Карту мережі</b>: які шляхи доставки зараз доступні.", tone="mem")
      + tech("MEM надсилає найприватнішим доступним каналом. Якщо лишається лише менш приватний, "
             "він показує, що саме стане відомо, і питає згоди.",
             "Перевірено на Samsung J5 (Android 9) і S6 (Android 7).")
      + '</div><div class="phones">' + phone("mem-netmap", "Карта мережі: Bluetooth, Wi-Fi, хаб, MEM поруч", w=380)
      + phone("mem-channels", "Канали: хто що може дізнатися", w=380) + '</div></div>',
      chip="Етап 2", title="Поставити MEM на телефон", tone="mem",
      sub="Месенджер — це «дорога». Без нього міні-застосунку нікуди надсилати запити.",
      label="Етап 2 · MEM на телефоні", secs=7)

# 8. Етап 3 — пакет
slide('<div class="two"><div class="phones">' + phone("mem-install", "Екран встановлення: ключ розробника, сервіс, дії", w=380, tone="app")
      + phone("mem-miniapps", "Список міні-застосунків: «Під’єднано до сервісу»", w=380, tone="app") + '</div><div class="col">' + steps(
          "Отримайте файл <b>medimilstock-field.memext</b> від адміністратора: месенджером, з пошти чи на флешці.",
          "Торкніться файлу в менеджері файлів або завантаженнях — відкриється MEM.",
          "Або: <b>Меню → Міні-застосунки → Установити з файлу</b>. На Android 7 у виборі файлів "
          "утримуйте файл, потім «Відкрити».",
          "Перевірте <b>ключ розробника</b> й <b>сервіс</b> і натисніть «Установити».",
          "За мить з’явиться «Під’єднано до сервісу».", tone="app")
      + tech("Пакет підписаний ключем розробника MediMilStock; оновлення приймається лише з тим самим ключем.",
             "MEM показує всі дії пакета й термін життя їхніх запитів ще до встановлення.",
             "Межі: екран ≤ 64 КіБ, ≤ 32 дії, схема ≤ 16 КіБ; на телефоні — до 64 міні-застосунків.")
      + '</div></div>',
      chip="Етап 3", title="Встановити міні-застосунок", tone="app",
      sub="Один підписаний файл — і в MEM з’являється «MediMilStock».",
      label="Етап 3 · Встановити міні-застосунок", secs=7)

# 9. Етап 4 — прив’язка
flow = ('<div class="flow">'
        '<div class="fl mms"><small>Веб</small><b>Мої налаштування</b><span>Месенджер MEM</span></div><i>→</i>'
        '<div class="fl mms"><small>Веб</small><b>Прив’язати телефон</b><span>видає код</span></div><i>→</i>'
        '<div class="fl code"><small>одноразовий</small><b>••••-••••</b><span>діє 10 хвилин</span></div><i>→</i>'
        '<div class="fl app"><small>Телефон</small><b>Ввести код</b><span>у міні-застосунку</span></div><i>→</i>'
        '<div class="fl mem"><small>Готово</small><b>Ваше ім’я</b><span>на головному екрані</span></div></div>')
slide(flow + '<div class="two tight">' + browser("web-me-mem", w=1040, h=500,
      cap="Мої налаштування → Месенджер MEM: увімкнення, сповіщення, «Прив’язати телефон».")
      + '<div class="col">' + phone("m-home3", "Прив’язано: ім’я, мова, «Відв’язати цей телефон»", w=250, tone="app")
      + tech("Неприв’язаний телефон може лише about, home і link; далі кожен запит — з правами людини.") + '</div></div>',
      chip="Етап 4", title="Прив’язати телефон до свого облікового запису", tone="app",
      label="Етап 4 · Прив’язати телефон", secs=8)

# 10. Етап 5 — машина
slide('<div class="two"><div class="phones">' + phone("m-vehicles", "«Де працює цей телефон?» — машини зі станом", w=380, tone="mms")
      + phone("m-home", "Головний екран: LV-01, «Потребує уваги · 3 рядки нижче норми»", w=380, tone="mms")
      + '</div><div class="col">' + steps(
          "На головному екрані натисніть <b>«Змінити»</b> біля назви машини.",
          "Оберіть машину (бригаду) або польовий пункт. Видно стан: вільний, на виклику, поза строєм.",
          "Головний екран одразу каже, чи готова машина: <b>«Потребує уваги · 3 рядки нижче норми»</b>.",
          "Кнопки згруповано: <b>Перевірити</b>, <b>Записати</b>, <b>Нові товари</b>.")
      + tech("Використання й приймання — на машині або польовому пункті; перевірка укладки й "
             "поповнення — лише для машини.",
             "Кнопки, яких ваша роль не дозволяє (наприклад, «Прийняти товар» для медика), просто не показуються "
             "(пакет 14).") + '</div></div>',
      chip="Етап 5", title="Обрати машину або пункт", tone="mms",
      sub="Телефон працює «від імені» конкретної машини — облік завжди знає, де що лежить.",
      label="Етап 5 · Обрати машину", secs=7)

# 11. Етап 6 — сканування, GS1
gs1 = '''<div class="gs1">
 <div class="code"><span class="ai a1">(01)</span><span class="v a1">09506000134352</span><span class="ai a2">(17)</span><span class="v a2">271231</span><span class="ai a3">(10)</span><span class="v a3">LOT-2611</span><span class="ai a4">(21)</span><span class="v a4">HT1-55012</span></div>
 <div class="keys">
  <div class="k a1"><b>01 · GTIN</b><span>який це товар</span></div>
  <div class="k a2"><b>17 · термін</b><span>придатний до 31.12.2027</span></div>
  <div class="k a3"><b>10 · серія</b><span>партія виробника</span></div>
  <div class="k a4"><b>21 · серійний №</b><span>для апаратів</span></div>
  <div class="k a5"><b>00 · SSCC</b><span>палета чи відправлення: «скануйте упаковку»</span></div>
 </div></div>'''
slide('<div class="two"><div class="col wide">' + gs1 + steps(
          "<b>Сканувати упаковку</b> — дізнатися, що це, де ще є і скільки.",
          "<b>Перевірити укладку</b> — пройтися камерою по машині: кожен код у кадрі обведено, "
          "торкайтеся кожної одиниці, внизу — лічильник «Готово (N)».",
          "Кілька однакових кодів зливаються в один рядок із кількістю.",
          "Результат: що в нормі, чого бракує, що прострочується.", tone="mem")
      + '</div>' + phone("m-kitscan", "Сканер: нічого не передається, доки не натиснете «Готово»", w=360, tone="mem") + '</div>'
      + tech("Розпізнає GS1 DataMatrix і лінійні коди; контрольні цифри й дати перевіряє сервер — "
             "код можна підробити.",
             "Перевірка укладки — це «що пораховано», а не рух у журналі: сторінка машини показує її поруч "
             "із тим, що записано в обліку."),
      chip="Етап 6", title="Сканувати й перевіряти укладку", tone="mem",
      label="Етап 6 · Сканування й перевірка укладки", secs=8)

# 12. Етап 7 — записати
slide('<div class="three-ph">' + phone("m-use", "Використано на виклик: номер виклику, потім скан", w=330, tone="app")
      + phone("m-writeoff", "Списано: зламано, втрачено, прострочено", w=330, tone="app")
      + '<div class="col">' + card("Використано на виклик", "Списує з машини те, що використали: "
             "за відсканованою серією, інакше — спершу те, що раніше спливає (FEFO).", "app", "✚")
      + card("Списано", "Зламане, втрачене, прострочене — з причиною. Медик створює заявку, "
             "яка чекає погодження; комірник списує одразу.", "pink", "✕")
      + card("Переміщено до моєї машини", "Взято з машини іншого екіпажу — облік бачить, звідки й куди.", "mem", "⇄")
      + tech(
          "Записи йдуть через власні дії журналу від імені прив’язаної людини — під тими самими правилами, що й веб.",
          "Усе одного запиту — однією транзакцією. Відмовлено політикою — нічого не записано.",
          "Контрольовані речовини з телефона не списуються: для них — процедура аптеки.") + '</div></div>',
      chip="Етап 7", title="Записати: використано, списано, переміщено", tone="app",
      label="Етап 7 · Записати рух", secs=8)

# 13. Нові товари з поля
nflow = [
    ("Скан невідомого коду", "або «Новий товар без коду»", "app"),
    ("Опис на телефоні", "назва, кількість, ціна; як ужито", "app"),
    ("Тимчасова позиція", "+ місцевий код + записи в журнал", "mem"),
    ("Заявка «Новий товар із поля»", "склад перевіряє; > 500 грн — ще й бухгалтер", "mms"),
    ("Злиття дублів", "склад зводить у наявну позицію", "mms"),
]
nf = "".join(f'<div class="nf {t}"><span>{i}</span><b>{a}</b><small>{b}</small></div>'
             for i, (a, b, t) in enumerate(nflow, 1))
slide(f'<div class="nflow">{nf}</div><div class="two tight">'
      + '<div class="col">' + card("Встановлено в машину", "Деталь машини: лишається там, згодом її можна лише списати. "
             "Можна вказати, яку стару деталь вона замінила — та списується разом.", "mms", "⚙")
      + card("Зберігається на борту", "Запаси: у карантині, доки склад не перевірить.", "mem", "▤")
      + card("Використано одразу", "Записано як отримане й використане — нічого не лишається.", "app", "✓") + '</div>'
      + phone("m-home2", "Розділ «Нові товари»", w=280, tone="app") + '</div>',
      chip="Етап 7 · продовження", title="Нове в полі — без паперу", tone="app",
      sub="Купили лампу H7 у дорозі? Опишіть її на телефоні — склад перевірить пізніше.",
      label="Етап 7 · Нові товари з поля", secs=7)

# 14. Етап 8 — поповнення
slide('<div class="two"><div class="phones">' + phone("m-replenish", "Поповнення LV-01: уже запитано, заявки відкриті", w=340, tone="mms")
      + '</div><div class="col">' + browser("web-request", w=1080, h=360,
      cap="Та сама заявка у веб: «Restock of LV-01 to par (asked from MEM)» — склад виконує рух.")
      + steps("<b>Запросити поповнення</b>: MediMilStock рахує, чого бракує до норми укладки.",
              "Створює заявки на переміщення з бази — по одній на місце зберігання.",
              "Склад бачить їх у <b>Заявках</b> і натискає «Виконати: записати рух».",
              "Телефон показує, що вже запитано й у якому стані.") + '</div></div>',
      chip="Етап 8", title="Поповнення й заявки", tone="mms",
      sub="Із машини — запит, на складі — готова заявка. Ніхто нічого не переписує вручну.",
      label="Етап 8 · Поповнення й заявки", secs=8)

# 15. Етап 9 — погодження
slide('<div class="two">' + '<div class="col">' + browser("web-requests", w=900, h=250,
      cap="Заявки → «Чекають на мене»: те, що чекає вашого рішення.")
      + browser("web-inbox", w=900, h=220, cap="Сповіщення: дзвіночок у вебі.") + '</div><div class="col">' + steps(
          "Хтось подав заявку — MediMilStock пише сповіщення тим, хто має вирішити.",
          "На прив’язаний телефон приходить коротке речення й кількість того, що чекає.",
          "На головному екрані з’являється <b>«Вирішити щодо заявок»</b> — до 20 заявок.",
          "<b>Погодити</b> або <b>Відмовити</b> (з причиною) — під тими самими правилами, що й у вебі.",
          "Автор отримує відповідь: погоджено, відмовлено, виконано.", tone="mem")
      + tech("Завдання MemDelivery (черга mem): до 32 сповіщень на людину за 24 год (межа MEM), решта — "
             "у вебі. Не дійшло до вузла — 5 повторів.",
             "Хтось інший уже вирішив — телефон отримає already_decided. Рішення живе на хабі добу.",
             "Вимикачі: «Сповіщення MEM» у системі й «Сповіщення на мої телефони» в особистих.") + '</div></div>',
      chip="Етап 9", title="Погодження й сповіщення", tone="mem",
      label="Етап 9 · Погодження й сповіщення", secs=8)

# 16. Етап 10 — контроль
slide('<div class="mosaic">' + browser("web-fleet", w=860, cap="Автопарк: мапа, готовність кожної машини.")
      + browser("web-vehicle", w=860, cap="Машина LV-01: укладка, норма, на борту, пораховано, найближчий термін.")
      + browser("web-requests-all", w=860, cap="Усі заявки, зокрема з MEM.")
      + browser("web-stock", w=860, cap="Залишки: місця, серії, терміни, стани.") + '</div>',
      chip="Етап 10", title="Контроль на складі", tone="app",
      sub="Усе, що зроблено телефоном, одразу видно у вебі: автопарк, машина, заявки, залишки, журнал.",
      label="Етап 10 · Контроль на складі", secs=8)

# 17. Розбіжності й журнал
slide('<div class="two">' + browser("web-journal", w=1060, cap="Рух: кожна подія — хто, що, звідки, куди, коли.")
      + '<div class="col">' + card("Журнал лише дописується", "Подію не можна змінити чи видалити: помилку "
             "виправляють новою подією-виправленням. Так історія завжди чесна.", "mms", "⛓")
      + card("Розбіжності", "Те, що облік не зміг прийняти так, як сказано: використали більше, ніж записано; "
             "невідомий код; рух відхилено. Нічого не губиться — чекає на тих, хто коригує.", "pink", "⚠")
      + card("Хто, звідки, коли", "Кожен запис із телефона має автора (прив’язаний обліковий запис) і "
             "ключ mem:&lt;id&gt; — повтор не створить дубль.", "mem", "⌖") + '</div></div>',
      chip="Етап 10 · продовження", title="Журнал і розбіжності", tone="app",
      label="Етап 10 · Журнал і розбіжності", secs=7)

# 18. Без інтернету — приватність
grades = [
    ("P0", "Напряму, поруч", "QR на екрані, Bluetooth, Wi-Fi Direct", "лише люди поруч"),
    ("P1", "Локальна мережа", "Wi-Fi в базі чи машині", "мережа: адреси, час, розмір"),
    ("P2", "Свій хаб", "сервер MEM організації", "хаб: що є повідомлення, коли"),
    ("P3", "Кур’єри MEM", "інші телефони несуть далі", "кур’єр: розмір, час; вміст — ні"),
    ("P4", "Чужа платформа", "інший месенджер несе шифр", "платформа: хто кому"),
    ("P5", "Відкритий текст", "крайній випадок", "вміст — щоразу питає згоди"),
]
gr = "".join(f'<div class="gr gp{i}"><b>{a}</b><div><h4>{b}</h4><p>{c}</p><small>бачить: {d}</small></div></div>'
             for i, (a, b, c, d) in enumerate(grades))
slide('<div class="two"><div class="col wide"><div class="grades">' + gr + '</div>'
      + tech("Типова межа приватності для нового контакту — P3: P4 і P5 завжди питають.",
             "Без зв’язку запит чекає в черзі телефона; «кур’єр» може донести його до бази. "
             "Внизу екрана видно, яким шляхом прийшла остання відповідь: «Хаб · P2».") + '</div>'
      + phone("mem-channels", "Канали: що кожен відкриває", w=340, tone="mem") + '</div>',
      chip="Зв’язок", title="Без інтернету — теж працює", tone="mem",
      sub="MEM обирає найприватніший шлях, який зараз є. Вміст завжди зашифрований (крім P5).",
      label="Зв’язок без інтернету: P0–P5", secs=8)

# 19. Безпека
slide('<div class="sec">'
      + card("Шифрування від краю до краю", "Відкрити запит може лише вузол сервісу. Ed25519 — підписи, "
             "X25519 + HPKE — узгодження ключів, ChaCha20-Poly1305 — шифр, BLAKE3 — хеші, Argon2 — паролі копій.", "mem", "🔐")
      + card("Персона замість особи", "Кожен сервіс бачить окремий ідентифікатор. Два сервіси не можуть "
             "зв’язати одну людину; телефон і контакти не передаються.", "app", "👤")
      + card("Підписаний пакет", "Міні-застосунок підписаний ключем розробника; екран не може нічого "
             "завантажити з мережі — ні трекерів, ні сторонніх адрес.", "app", "✍")
      + card("Права ролі", "Кожен запит виконується з правами прив’язаної людини: ті самі політики, що й у вебі. "
             "Зайве не показується й не виконується.", "mms", "🛡")
      + card("Перевірка всього", "Схеми на телефоні, схеми й контрольні цифри GS1 на сервері: кожен запит — "
             "недовірений, поки не перевірено.", "mms", "✔")
      + card("Відв’язати будь-коли", "Телефон загубився? Відв’яжіть його в Моїх налаштуваннях або на самому "
             "телефоні — його запити більше не приймаються.", "pink", "⏏") + '</div>',
      chip="Безпека", title="Захищено на кожному кроці", tone="mms",
      label="Безпека", secs=7)

# 20. Ролі
roles = [
    ("Медик / екіпаж", "mem", ["перевірка укладки", "використано на виклик", "списання → заявка", "поповнення", "нові товари"]),
    ("Комірник", "mms", ["прийняти товар (у карантин)", "списати одразу", "виконати заявки", "звести дублі"]),
    ("Погоджувач", "app", ["«Вирішити щодо заявок»", "погодити / відмовити", "сповіщення на телефон"]),
    ("Адміністратор", "pink", ["увімкнути MEM", "видати пакет .memext", "ролі й облікові записи", "резервні копії вузла"]),
]
rl = "".join(f'<div class="role {t}"><h3>{n}</h3><ul>' + "".join(f"<li>{x}</li>" for x in xs) + '</ul></div>'
             for n, t, xs in roles)
slide(f'<div class="roles">{rl}</div>' + tech(
    "Ролі задаються у вебі (Облікові записи → ролі). Міні-застосунок отримує прапорці can_use / can_receive "
    "і просто не показує недоступне; сервер однаково перевіряє кожен запит."),
      chip="Хто що робить", title="Ролі: кожному — своє", tone="app",
      label="Ролі", secs=7)

# 21. Розгортання
deploy = '''<div class="stack">
 <div class="layer mem"><b>Телефони</b><span>MEM + міні-застосунок · Android 7+</span></div>
 <div class="layer hub"><b>Хаб MEM</b><span>wss://…/v1 · зберігає й передає зашифроване</span></div>
 <div class="layer srv"><b>Сервер організації · Docker Compose</b>
  <div class="boxes"><div class="bx mms">app<br><small>MediMilStock</small></div><div class="bx mem">mem-botd<br><small>мережа app</small></div><div class="bx db">db<br><small>PostgreSQL 19 + PostGIS</small></div></div>
  <div class="vols"><span>том db_data</span><span>том files</span><span>том mem_profile ⚠</span></div></div>
</div>'''
slide('<div class="two">' + deploy + '<div class="col">' + tech(
    "COMPOSE_PROFILES=mem — запускає вузол; MEM_BOTD_TOKEN_FILE — токен вузла (лише на сервері).",
    "MEM_HUB, MEM_NAME — хаб і назва сервісу, яку бачать люди.",
    "Пакет збирає й підписує mem/pack.sh; ключ розробника — зберігати офлайн, кожне оновлення — "
    "лише з ним і з вищою версією.",
    "Резервні копії: база (pg_dump), файли, профіль вузла (mem_profile.tgz).",
    title="Для адміністратора") + tech(
    "ui.rfwtxt — екран (перемикається за data.screen; слова — з data.t)",
    "&lt;дія&gt;.schema.json — дані кожної дії; state.schema.json — форма відповіді",
    "VERSION — підвищувати для кожного виданого пакета",
    title="Що в пакеті") + '</div></div>',
      chip="Технічно", title="Як це розгорнуто", tone="mms",
      label="Розгортання", secs=7)

# 22. Поради
faq = [
    ("«Запити в дорозі · доставлено, чекаємо на відповідь»", "Запит уже в дорозі; відповідь прийде, щойно сервер її надішле. Нічого повторювати не треба — дубль не запишеться."),
    ("«Остання відповідь прийшла через Хаб · P2»", "Видно, яким шляхом прийшла відповідь: поруч, Wi-Fi, хаб чи кур’єр."),
    ("Немає зв’язку", "Працюйте далі: запити чекають у черзі й підуть, щойно з’явиться будь-який шлях."),
    ("Файл .memext не відкривається (Android 7)", "У виборі файлів утримуйте файл, потім «Відкрити» — або відкрийте його з менеджера файлів."),
    ("Код SSCC", "Це палета чи відправлення, а не товар: відскануйте код на упаковці."),
    ("Загубили телефон", "Мої налаштування → Месенджер MEM → відв’язати; або повідомте адміністратора."),
]
fq = "".join(f'<div class="faq"><h4>{q}</h4><p>{a}</p></div>' for q, a in faq)
slide(f'<div class="faqs">{fq}</div>',
      chip="Щодня", title="Поради для щоденної роботи", tone="mem",
      label="Поради", secs=7)

# 23. Цикл
import math
_names = ["Сервер", "MEM", "Пакет", "Прив’язка", "Машина", "Скан", "Запис", "Поповнення", "Погодження", "Контроль"]
_nodes = "".join(
    f'<div class="cn" style="left:{410 + 278 * math.sin(2 * math.pi * i / 10):.0f}px;'
    f'top:{370 - 278 * math.cos(2 * math.pi * i / 10) + 48:.0f}px"><b>{i + 1}</b>{n}</div>'
    for i, n in enumerate(_names))
cyc = ('<div class="cycle"><div class="ring"></div>' + _nodes +
       '<div class="center"><span class="t-mms">MediMilStock</span><span class="t-mem">MEM</span>'
       '<span class="t-app">міні-застосунок</span></div></div>')
slide('<div class="two">' + cyc + '<div class="col">'
      + card("Один раз", "Етапи 1–4: сервер, MEM, пакет, прив’язка — і телефон готовий.", "mms", "①")
      + card("Щодня", "Етапи 5–9: машина, скан, запис, поповнення, погодження — кілька дотиків.", "mem", "↻")
      + card("Завжди видно", "Етап 10: усе одразу у вебі — від автопарку до журналу.", "app", "◉") + '</div></div>',
      chip="Підсумок", title="Увесь цикл на одному слайді", tone="mms",
      label="Підсумок: увесь цикл", secs=7)

# 24. Кінець
slide('''<div class="title-wrap end">
  <div class="big"><span class="t-mms">MediMilStock</span><span class="plus">+</span><span class="t-mem">MEM</span><span class="plus">+</span><span class="t-app">міні-застосунок</span></div>
  <p class="lead">Склад знає, що в машині. Машина знає, що їй потрібно. Зв’язок знаходить дорогу сам.</p>
  <div class="pills"><span class="pill mms">Етапи 1–4: один раз</span><span class="pill mem">Етапи 5–9: щодня</span><span class="pill app">Етап 10: завжди видно</span></div>
</div>''', cls="title", label="Дякуємо", secs=5)

CSS = HERE.joinpath("deck.css").read_text(encoding="utf-8")
html = ('<!DOCTYPE html><html lang="uk"><head><meta charset="utf-8">'
        '<title>MediMilStock + MEM + міні-застосунок</title>'
        '<link rel="preconnect" href="https://fonts.googleapis.com">'
        '<link href="https://fonts.googleapis.com/css2?family=Unbounded:wght@500;700;800&family=Manrope:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;600&display=swap" rel="stylesheet">'
        f'<style>{CSS}</style></head><body>' + "".join(s for s, _, _ in SLIDES) + '</body></html>')
HERE.joinpath("deck.html").write_text(html, encoding="utf-8")
HERE.joinpath("scenes.json").write_text(json.dumps(
    [{"n": i, "label": l, "secs": s} for i, (_, l, s) in enumerate(SLIDES, 1)], ensure_ascii=False, indent=1),
    encoding="utf-8")
print(f"{len(SLIDES)} slides → deck.html")
