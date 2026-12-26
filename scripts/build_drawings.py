"""Builds one page per drawing, in four languages, plus a gallery, a Drawing of the day
page and the sitemap.

Runs by itself on GitHub every day (.github/workflows/build.yml) and whenever
templates.json changes, so a drawing added to the app gets its own page with no work.

    python scripts/build_drawings.py
"""

import datetime
import html
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://lofil6254-ux.github.io/blayza-privacy/"
PLAY = "https://play.google.com/store/apps/details?id=com.artracing.studio"
LANGS = ["en", "es", "fr", "ar"]

# Pages written by hand that also belong in the sitemap.
STATIC = [
    ("", "1.0"), ("is-tracing-cheating.html", "0.6"), ("trace-without-printer.html", "0.6"),
    ("how-to-draw-anime-eyes.html", "0.6"), ("ways-to-trace-a-drawing.html", "0.6"),
    ("draw-a-face-proportions.html", "0.6"), ("trace-photo-android.html", "0.6"),
    ("press.html", "0.3"), ("privacy-policy.html", "0.3"),
]

T = {
    "en": {
        "dir": "ltr", "prefix": "",
        "title": "How to Draw {name} — Easy {cat} Drawing to Trace",
        "desc": "Draw {name} step by step: a {level} {cat_l} drawing you can trace onto real paper with your phone camera. Free, with a printable-free AR method.",
        "h1": "How to draw {name}",
        "meta": "{cat} drawing · {level_c} level · trace it on real paper",
        "intro": "{name} is a {level} {cat_l} drawing with clean black outlines. You do not need to print it: open it in AR Draw Anime, point your phone at a sheet of paper and the picture appears on the page, ready to trace with a pencil.",
        "steps_h": "Steps",
        "steps": [
            "Put your phone on a glass or a stand about 30 cm above a flat sheet of paper, in good light.",
            "Open {name} in the app and lower the opacity until you can see both the picture and your pencil.",
            "Trace the big outer shape first with light lines. Do not press hard yet.",
            "Add the inner lines: face, hands, clothes and folds.",
            "Go over the final lines with a darker pencil or a pen.",
            "Add shadows last, using the picture as a guide for where the dark areas are.",
        ],
        "tip_h": "Tip for this drawing",
        "tips": {
            "Anime": "Spend the most time on the eyes and the hair. Those two parts decide whether it looks like anime.",
            "Fighters": "Trace the line of the pose first, from head to feet. If the pose is right, the rest falls into place.",
            "Dark": "Keep the black areas for the very end. Fill them in one direction so they look even.",
            "Creatures": "Draw wings, tails and claws with one smooth stroke each instead of many short ones.",
        },
        "free": "Free in the app.", "video": "Unlocks free with a short video in the app.",
        "cta": "Trace {name} on paper — free on Google Play",
        "cta_note": "Android · no account · works without AR too",
        "more": "More drawings to trace", "all": "See all drawings",
        "gallery_title": "Anime Drawings to Trace — {n} Free Easy Drawings",
        "gallery_desc": "{n} anime drawings to trace on real paper with your phone: heroes, fighters, dark characters and creatures, from easy to hard.",
        "gallery_h1": "Anime drawings to trace",
        "gallery_intro": "Pick a drawing, open it in AR Draw Anime and trace it onto real paper. A new Drawing of the day appears every day.",
        "today_title": "Drawing of the Day — {date}",
        "today_desc": "Today’s anime drawing to trace: {name}. A new drawing every day.",
        "today_h1": "Drawing of the day: {name}",
        "today_intro": "Every day the app picks one drawing to trace. Today it is {name}. Come back tomorrow for a new one.",
        "today_link": "Drawing of the day",
        "levels": {"easy": "easy", "medium": "medium", "hard": "hard"},
        "cats": {"Anime": "anime", "Fighters": "fighter", "Dark": "dark", "Creatures": "creature"},
        "home": "Home",
    },
    "es": {
        "dir": "ltr", "prefix": "es/",
        "title": "Cómo dibujar {name} — Dibujo {cat_l} fácil para calcar",
        "desc": "Dibuja {name} paso a paso: un dibujo {cat_l} de nivel {level} que puedes calcar en papel real con la cámara del teléfono. Gratis y sin imprimir.",
        "h1": "Cómo dibujar {name}",
        "meta": "Dibujo {cat_l} · nivel {level} · cálcalo en papel real",
        "intro": "{name} es un dibujo {cat_l} de nivel {level} con contornos negros limpios. No necesitas imprimirlo: ábrelo en AR Draw Anime, apunta el teléfono a una hoja y la imagen aparece sobre el papel, lista para calcar con lápiz.",
        "steps_h": "Pasos",
        "steps": [
            "Pon el teléfono sobre un vaso o un soporte, a unos 30 cm de una hoja plana, con buena luz.",
            "Abre {name} en la app y baja la opacidad hasta ver la imagen y tu lápiz a la vez.",
            "Calca primero la forma grande de fuera con líneas suaves. No aprietes todavía.",
            "Añade las líneas de dentro: cara, manos, ropa y pliegues.",
            "Repasa las líneas finales con un lápiz más oscuro o un bolígrafo.",
            "Añade las sombras al final, usando la imagen para ver dónde van las zonas oscuras.",
        ],
        "tip_h": "Consejo para este dibujo",
        "tips": {
            "Anime": "Dedica más tiempo a los ojos y al pelo. Esas dos partes hacen que parezca anime.",
            "Fighters": "Calca primero la línea de la pose, de la cabeza a los pies. Si la pose está bien, lo demás sale solo.",
            "Dark": "Deja las zonas negras para el final. Rellénalas en una sola dirección para que queden parejas.",
            "Creatures": "Dibuja alas, colas y garras con un solo trazo suave en vez de muchos cortos.",
        },
        "free": "Gratis en la app.", "video": "Se desbloquea gratis con un video corto en la app.",
        "cta": "Calca {name} en papel — gratis en Google Play",
        "cta_note": "Android · sin cuenta · funciona también sin AR",
        "more": "Más dibujos para calcar", "all": "Ver todos los dibujos",
        "gallery_title": "Dibujos anime para calcar — {n} dibujos fáciles gratis",
        "gallery_desc": "{n} dibujos anime para calcar en papel real con el teléfono: héroes, luchadores, personajes oscuros y criaturas, de fácil a difícil.",
        "gallery_h1": "Dibujos anime para calcar",
        "gallery_intro": "Elige un dibujo, ábrelo en AR Draw Anime y cálcalo en papel real. Cada día hay un Dibujo del día nuevo.",
        "today_title": "Dibujo del día — {date}",
        "today_desc": "El dibujo anime de hoy para calcar: {name}. Un dibujo nuevo cada día.",
        "today_h1": "Dibujo del día: {name}",
        "today_intro": "Cada día la app elige un dibujo para calcar. Hoy es {name}. Vuelve mañana para uno nuevo.",
        "today_link": "Dibujo del día",
        "levels": {"easy": "fácil", "medium": "medio", "hard": "difícil"},
        "cats": {"Anime": "anime", "Fighters": "de luchador", "Dark": "oscuro", "Creatures": "de criatura"},
        "home": "Inicio",
    },
    "fr": {
        "dir": "ltr", "prefix": "fr/",
        "title": "Comment dessiner {name} — Dessin {cat_l} facile à décalquer",
        "desc": "Dessine {name} étape par étape : un dessin {cat_l} de niveau {level} à décalquer sur une vraie feuille avec la caméra du téléphone. Gratuit, sans imprimante.",
        "h1": "Comment dessiner {name}",
        "meta": "Dessin {cat_l} · niveau {level} · à décalquer sur papier",
        "intro": "{name} est un dessin {cat_l} de niveau {level} avec des contours noirs nets. Pas besoin de l’imprimer : ouvre-le dans AR Draw Anime, vise une feuille avec ton téléphone et l’image apparaît sur le papier, prête à être décalquée au crayon.",
        "steps_h": "Étapes",
        "steps": [
            "Pose ton téléphone sur un verre ou un support, à environ 30 cm d’une feuille plate, avec une bonne lumière.",
            "Ouvre {name} dans l’app et baisse l’opacité pour voir l’image et ton crayon en même temps.",
            "Décalque d’abord la grande forme extérieure avec des traits légers. N’appuie pas encore.",
            "Ajoute les traits intérieurs : visage, mains, vêtements et plis.",
            "Repasse les traits finaux avec un crayon plus foncé ou un stylo.",
            "Ajoute les ombres à la fin, en suivant l’image pour savoir où vont les zones sombres.",
        ],
        "tip_h": "Conseil pour ce dessin",
        "tips": {
            "Anime": "Passe le plus de temps sur les yeux et les cheveux. Ce sont eux qui donnent le style anime.",
            "Fighters": "Décalque d’abord la ligne de la pose, de la tête aux pieds. Si la pose est juste, le reste suit.",
            "Dark": "Garde les zones noires pour la fin. Remplis-les dans un seul sens pour qu’elles soient régulières.",
            "Creatures": "Dessine les ailes, les queues et les griffes d’un seul trait souple plutôt qu’avec plein de petits traits.",
        },
        "free": "Gratuit dans l’app.", "video": "Se débloque gratuitement avec une courte vidéo dans l’app.",
        "cta": "Décalque {name} sur papier — gratuit sur Google Play",
        "cta_note": "Android · sans compte · fonctionne aussi sans AR",
        "more": "Plus de dessins à décalquer", "all": "Voir tous les dessins",
        "gallery_title": "Dessins anime à décalquer — {n} dessins faciles gratuits",
        "gallery_desc": "{n} dessins anime à décalquer sur une vraie feuille avec ton téléphone : héros, combattants, personnages sombres et créatures, du facile au difficile.",
        "gallery_h1": "Dessins anime à décalquer",
        "gallery_intro": "Choisis un dessin, ouvre-le dans AR Draw Anime et décalque-le sur une vraie feuille. Un nouveau Dessin du jour chaque jour.",
        "today_title": "Dessin du jour — {date}",
        "today_desc": "Le dessin anime du jour à décalquer : {name}. Un nouveau dessin chaque jour.",
        "today_h1": "Dessin du jour : {name}",
        "today_intro": "Chaque jour, l’app choisit un dessin à décalquer. Aujourd’hui, c’est {name}. Reviens demain pour un nouveau.",
        "today_link": "Dessin du jour",
        "levels": {"easy": "facile", "medium": "moyen", "hard": "difficile"},
        "cats": {"Anime": "anime", "Fighters": "de combattant", "Dark": "sombre", "Creatures": "de créature"},
        "home": "Accueil",
    },
    "ar": {
        "dir": "rtl", "prefix": "ar/",
        "title": "طريقة رسم {name} — رسمة {cat_l} سهلة للنسخ",
        "desc": "ارسم {name} خطوة بخطوة: رسمة {cat_l} بمستوى {level} يمكنك نسخها على ورقة حقيقية بكاميرا هاتفك. مجانًا وبدون طابعة.",
        "h1": "طريقة رسم {name}",
        "meta": "رسمة {cat_l} · مستوى {level} · انسخها على ورق حقيقي",
        "intro": "{name} رسمة {cat_l} بمستوى {level} بخطوط سوداء واضحة. لا تحتاج إلى طباعتها: افتحها في AR Draw Anime، ووجّه هاتفك نحو ورقة فتظهر الصورة على الورقة، جاهزة للنسخ بقلم رصاص.",
        "steps_h": "الخطوات",
        "steps": [
            "ضع هاتفك على كوب أو حامل على ارتفاع 30 سم تقريبًا فوق ورقة مستوية، في إضاءة جيدة.",
            "افتح {name} في التطبيق وخفّف الشفافية حتى ترى الصورة وقلمك معًا.",
            "انسخ الشكل الخارجي الكبير أولًا بخطوط خفيفة. لا تضغط بقوة بعد.",
            "أضف الخطوط الداخلية: الوجه واليدين والملابس والطيّات.",
            "مرّر على الخطوط النهائية بقلم أغمق أو بقلم حبر.",
            "أضف الظلال في النهاية، واستعن بالصورة لتعرف مكان المناطق الداكنة.",
        ],
        "tip_h": "نصيحة لهذه الرسمة",
        "tips": {
            "Anime": "اقضِ معظم الوقت على العينين والشعر. هذان الجزآن يصنعان أسلوب الأنمي.",
            "Fighters": "انسخ خط الوضعية أولًا من الرأس إلى القدمين. إذا كانت الوضعية صحيحة فالباقي سهل.",
            "Dark": "اترك المناطق السوداء للنهاية. املأها في اتجاه واحد لتبدو متساوية.",
            "Creatures": "ارسم الأجنحة والذيول والمخالب بخط واحد ناعم بدل خطوط قصيرة كثيرة.",
        },
        "free": "مجانية في التطبيق.", "video": "تُفتح مجانًا بمشاهدة فيديو قصير في التطبيق.",
        "cta": "انسخ {name} على الورق — مجانًا على Google Play",
        "cta_note": "أندرويد · بدون حساب · يعمل أيضًا بدون AR",
        "more": "رسومات أخرى للنسخ", "all": "كل الرسومات",
        "gallery_title": "رسومات أنمي للنسخ — {n} رسمة سهلة مجانية",
        "gallery_desc": "{n} رسمة أنمي لنسخها على ورق حقيقي بهاتفك: أبطال ومقاتلون وشخصيات غامضة ومخلوقات، من السهل إلى الصعب.",
        "gallery_h1": "رسومات أنمي للنسخ",
        "gallery_intro": "اختر رسمة، افتحها في AR Draw Anime وانسخها على ورقة حقيقية. هناك رسمة يوم جديدة كل يوم.",
        "today_title": "رسمة اليوم — {date}",
        "today_desc": "رسمة الأنمي لهذا اليوم للنسخ: {name}. رسمة جديدة كل يوم.",
        "today_h1": "رسمة اليوم: {name}",
        "today_intro": "كل يوم يختار التطبيق رسمة للنسخ. اليوم هي {name}. عد غدًا لرسمة جديدة.",
        "today_link": "رسمة اليوم",
        "levels": {"easy": "سهل", "medium": "متوسط", "hard": "صعب"},
        "cats": {"Anime": "أنمي", "Fighters": "مقاتل", "Dark": "غامضة", "Creatures": "مخلوق"},
        "home": "الرئيسية",
    },
}

EASY = {"en": "Easy ", "es": " fácil", "fr": " facile", "ar": " سهلة"}

STEPS_BY_LEVEL = {"easy": [0, 1, 2, 4], "medium": [0, 1, 2, 3, 4], "hard": [0, 1, 2, 3, 4, 5]}

CSS_EXTRA = """
.draw-img { width: 100%; max-width: 520px; display: block; margin: 8px auto 26px;
  background: #fff; border: 1px solid var(--line); border-radius: 14px; }
.big-cta { display: block; text-align: center; background: var(--teal); color: #fff;
  font-weight: 700; text-decoration: none; padding: 16px 20px; border-radius: 12px; margin: 26px 0 6px; }
.big-cta:hover { background: #0b5f53; }
.cta-note-dark { display: block; text-align: center; font-size: .9rem; color: var(--muted); }
.grid { display: grid; gap: 14px; grid-template-columns: repeat(auto-fill, minmax(150px, 1fr)); margin-top: 22px; }
.grid a { display: block; text-decoration: none; color: var(--ink); font-size: .93rem; }
.grid img { width: 100%; aspect-ratio: 1; object-fit: contain; background: #fff;
  border: 1px solid var(--line); border-radius: 12px; display: block; margin-bottom: 6px; }
.langs { font-size: .9rem; margin-top: 4px; }
.langs a { margin-inline-end: 10px; }
[dir=rtl] ul, [dir=rtl] ol { padding-left: 0; padding-right: 24px; }
"""

LANG_NAMES = {"en": "English", "es": "Español", "fr": "Français", "ar": "العربية"}


def esc(s):
    return html.escape(s, quote=True)


def play(medium, lang):
    return f"{PLAY}&referrer=utm_source%3Dwebsite%26utm_medium%3D{medium}%26utm_campaign%3D{lang}"


def rel_root(lang, depth):
    """Path from a page back to the site root. depth = folders below the language root."""
    return "../" * (depth + (1 if T[lang]["prefix"] else 0))


def alternates(path_for):
    out = [f'<link rel="alternate" hreflang="{l}" href="{SITE}{path_for(l)}">' for l in LANGS]
    out.append(f'<link rel="alternate" hreflang="x-default" href="{SITE}{path_for("en")}">')
    return "\n".join(out)


def lang_links(lang, path_for, up):
    return '<p class="langs">' + "".join(
        f'<a href="{up}{path_for(l)}" hreflang="{l}">{LANG_NAMES[l]}</a>' for l in LANGS if l != lang
    ) + "</p>"


def page(lang, title, desc, canonical_path, path_for, up, body, image=None, ld=None):
    t = T[lang]
    img = image or f"{SITE}img/share.png"
    ld_block = f'<script type="application/ld+json">\n{json.dumps(ld, ensure_ascii=False, indent=1)}\n</script>' if ld else ""
    return f"""<!doctype html>
<html lang="{lang}" dir="{t['dir']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{SITE}{canonical_path}">
{alternates(path_for)}
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{img}">
<meta property="og:type" content="article">
<link rel="icon" href="{up}img/icon.png">
<link rel="stylesheet" href="{up}style.css">
<link rel="stylesheet" href="{up}draw.css">
{ld_block}
</head>
<body>

<div class="sitebar">
  <div class="wrap">
    <img src="{up}img/icon.png" alt="" width="34" height="34">
    <a href="{up}">AR Draw Anime: Trace Sketch</a>
  </div>
</div>

<article>
  <div class="wrap narrow">
{body}
  </div>
</article>

<footer>
  <div class="wrap">
    <span>AR Draw Anime: Trace Sketch &mdash; by blayza</span>
    <span><a href="{up}">{t['home']}</a> &middot; <a href="{up}privacy-policy.html">Privacy policy</a></span>
  </div>
</footer>

</body>
</html>
"""


def fill(s, d):
    return s.format(**d)


def words(lang, d):
    t = T[lang]
    return {
        "name": d["title"],
        "cat": d["category"],
        "cat_l": t["cats"].get(d["category"], d["category"].lower()),
        "level": t["levels"].get(d.get("level", "medium"), "medium"),
        "level_c": t["levels"].get(d.get("level", "medium"), "medium").capitalize(),
    }


def draw_path(lang, id_):
    return f"{T[lang]['prefix']}draw/{id_}.html"


def drawing_body(lang, d, others, up, medium):
    t = T[lang]
    w = words(lang, d)
    steps = "\n".join(f"      <li>{esc(fill(t['steps'][i], w))}</li>" for i in STEPS_BY_LEVEL.get(d.get("level"), STEPS_BY_LEVEL["medium"]))
    tip = t["tips"].get(d["category"], t["tips"]["Anime"])
    access = t["video"] if d.get("pro") else t["free"]
    more = "\n".join(
        f'      <a href="{o["id"]}.html"><img src="{o["url"]}" alt="{esc(o["title"])}" loading="lazy" width="150" height="150">{esc(o["title"])}</a>'
        for o in others
    )
    return f"""    <h1>{esc(fill(t['h1'], w))}</h1>
    <p class="meta">{esc(fill(t['meta'], w))}</p>
    {lang_links(lang, lambda l: draw_path(l, d['id']), up)}
    <img class="draw-img" src="{d['url']}" alt="{esc(fill(t['h1'], w))}" width="520" height="520">
    <p>{esc(fill(t['intro'], w))} {esc(access)}</p>
    <a class="big-cta" href="{play(medium, lang)}">{esc(fill(t['cta'], w))}</a>
    <span class="cta-note-dark">{esc(t['cta_note'])}</span>
    <h2>{esc(t['steps_h'])}</h2>
    <ol>
{steps}
    </ol>
    <h2>{esc(t['tip_h'])}</h2>
    <p>{esc(tip)}</p>
    <div class="more">
      <h2>{esc(t['more'])}</h2>
      <div class="grid">
{more}
      </div>
      <p style="margin-top:18px"><a href="index.html">{esc(t['all'])}</a> &middot; <a href="today.html">{esc(t['today_link'])}</a></p>
    </div>"""


def today_pick(items, today):
    # Same rule as the app: day number modulo the list size.
    day = (datetime.datetime(today.year, today.month, today.day) - datetime.datetime(1970, 1, 1)).days
    return items[day % len(items)]


def write(rel, text):
    path = os.path.join(ROOT, rel.replace("/", os.sep))
    os.makedirs(os.path.dirname(path), exist_ok=True)
    old = open(path, encoding="utf-8").read() if os.path.exists(path) else None
    if old != text:
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(text)


def main():
    data = json.load(open(os.path.join(ROOT, "templates.json"), encoding="utf-8"))
    hidden = set(data.get("hidden", []))
    items = [d for d in data["templates"] if d["id"] not in hidden]
    today = datetime.date.today()
    write("draw.css", CSS_EXTRA.lstrip())

    for lang in LANGS:
        t = T[lang]
        up = rel_root(lang, 1)
        # One page per drawing.
        for i, d in enumerate(items):
            w = words(lang, d)
            others = [items[(i + k) % len(items)] for k in range(1, 7)]
            ld = {
                "@context": "https://schema.org", "@type": "HowTo",
                "name": fill(t["h1"], w), "description": fill(t["desc"], w),
                "image": d["url"], "inLanguage": lang,
                "step": [{"@type": "HowToStep", "text": fill(t["steps"][s], w)}
                         for s in STEPS_BY_LEVEL.get(d.get("level"), STEPS_BY_LEVEL["medium"])],
            }
            title = fill(t["title"], w)
            if d.get("level") == "hard":
                # Do not call a hard drawing easy.
                title = title.replace(EASY[lang], "").replace("  ", " ")
            write(draw_path(lang, d["id"]), page(
                lang, title, fill(t["desc"], w), draw_path(lang, d["id"]),
                lambda l, i=d["id"]: draw_path(l, i), up,
                drawing_body(lang, d, others, up, "draw-" + d["id"]), d["url"], ld))

        # Gallery.
        n = len(items)
        grid = "\n".join(
            f'      <a href="{d["id"]}.html"><img src="{d["url"]}" alt="{esc(d["title"])}" loading="lazy" width="150" height="150">{esc(d["title"])}</a>'
            for d in items)
        gp = lambda l: f"{T[l]['prefix']}draw/index.html"
        body = f"""    <h1>{esc(t['gallery_h1'])}</h1>
    {lang_links(lang, gp, up)}
    <p>{esc(t['gallery_intro'])}</p>
    <p><a href="today.html">{esc(t['today_link'])}</a></p>
    <div class="grid">
{grid}
    </div>
    <a class="big-cta" href="{play('gallery', lang)}">{esc(fill(t['cta'], {'name': 'AR Draw Anime'}))}</a>"""
        write(gp(lang), page(lang, t["gallery_title"].format(n=n), t["gallery_desc"].format(n=n),
                             gp(lang), gp, up, body))

        # Drawing of the day: rebuilt every day by the GitHub workflow.
        d = today_pick(items, today)
        w = words(lang, d)
        tp = lambda l: f"{T[l]['prefix']}draw/today.html"
        others = [items[(items.index(d) + k) % n] for k in range(1, 7)]
        body = f"""    <h1>{esc(fill(t['today_h1'], w))}</h1>
    <p class="meta">{today.isoformat()}</p>
    {lang_links(lang, tp, up)}
    <img class="draw-img" src="{d['url']}" alt="{esc(d['title'])}" width="520" height="520">
    <p>{esc(fill(t['today_intro'], w))}</p>
    <a class="big-cta" href="{play('today', lang)}">{esc(fill(t['cta'], w))}</a>
    <span class="cta-note-dark">{esc(t['cta_note'])}</span>
    <p style="margin-top:20px"><a href="{d['id']}.html">{esc(fill(t['h1'], w))}</a></p>
    <div class="more">
      <h2>{esc(t['more'])}</h2>
      <div class="grid">
""" + "\n".join(
            f'      <a href="{o["id"]}.html"><img src="{o["url"]}" alt="{esc(o["title"])}" loading="lazy" width="150" height="150">{esc(o["title"])}</a>'
            for o in others) + f"""
      </div>
      <p style="margin-top:18px"><a href="index.html">{esc(t['all'])}</a></p>
    </div>"""
        write(tp(lang), page(lang, fill(t["today_title"], {"date": today.isoformat()}),
                             fill(t["today_desc"], w), tp(lang), tp, up, body, d["url"]))

    # Sitemap: hand-written pages plus every generated page, with language links.
    day = today.isoformat()
    urls = [f"  <url><loc>{SITE}{p}</loc><lastmod>{day}</lastmod><priority>{pr}</priority></url>" for p, pr in STATIC]

    def group(path_for, pr):
        alts = "".join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{path_for(l)}"/>' for l in LANGS)
        return [f"  <url><loc>{SITE}{path_for(l)}</loc><lastmod>{day}</lastmod><priority>{pr}</priority>{alts}</url>" for l in LANGS]

    urls += group(lambda l: f"{T[l]['prefix']}draw/index.html", "0.9")
    urls += group(lambda l: f"{T[l]['prefix']}draw/today.html", "0.8")
    for d in items:
        urls += group(lambda l, i=d["id"]: draw_path(l, i), "0.7")
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n'
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(urls) + "\n</urlset>\n")
    print(f"built {len(items)} drawings x {len(LANGS)} languages")


if __name__ == "__main__":
    main()
