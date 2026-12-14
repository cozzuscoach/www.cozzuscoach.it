"""Post extra: Cozzu's Team alla Salento Half Marathon (40ª edizione), Collepasso, 13/12/2026.
Nomi e tempi forniti da Biagio il 14/12 con richiesta di pubblicare. Foto di Luigi Costantini e Giorgia Cannella
in /tmp/cozzus/atleti: non vanno nel repository."""
import render as R
from render import C, esc
from comune import *

A = f"{TMP}/atleti"
team = [("Biagio Riso", "1h12'11\"", "1° assoluto"), ("Oliver Jr", "1h20'34\"", ""), ("Salvatore Marini", "1h26'25\"", ""),
        ("Giorgio Martella", "1h35'18\"", ""), ("Gianluca Ciardo", "1h39'11\"", "")]


def tabella(s):
    W, H = 1080, 1350
    rows = "".join(f'''<div style="display:flex;justify-content:space-between;align-items:baseline;padding:26px 0;border-top:2px solid rgba(221,240,244,.25)">
 <div><span class="c" style="font-weight:800;font-size:64px;text-transform:uppercase">{esc(n)}</span>{f'<span class="kick" style="font-size:26px;margin-left:18px;vertical-align:14px">{esc(b)}</span>' if b else ''}</div>
 <span class="c" style="font-weight:900;font-size:72px;color:{C['sun']}">{esc(t)}</span></div>''' for n, t, b in s["rows"])
    shade = "linear-gradient(180deg,rgba(7,63,80,.55) 0%,rgba(7,63,80,.2) 22%,rgba(7,63,80,.92) 42%,rgba(7,63,80,.98) 100%)"
    return W, H, f"""
<div class="frame" style="width:{W}px;height:{H}px;background:{C['deep']}"><div class="ph" style="background-image:url(file://{s['img']});background-position:{s.get('pos','50% 0%')};height:{s.get('h',721)}px;background-size:cover"></div>
<div style="position:absolute;inset:0;background:{shade}"></div>
<div style="position:absolute;left:72px;top:72px;right:72px;display:flex;justify-content:space-between;align-items:center">
  <span class="kick" style="font-size:30px">{esc(s['label'])}</span><span class="brand" style="font-size:30px"><i></i>Cozzu's Coach</span></div>
<div style="position:absolute;left:72px;right:72px;bottom:80px">
  <div class="c" style="font-weight:900;font-size:96px;line-height:.92;text-transform:uppercase;margin-bottom:28px">{esc(s['title'])}</div>{rows}
</div></div>"""


R.KINDS["tabella"] = tabella

slides = [
    dict(kind="athlete", label="Salento Half Marathon · 40ª edizione", name="Biagio Riso", cat="1° ASSOLUTO", time="1h12'11\"",
         foot="21,1 KM", img=f"{A}/riso_arrivo.jpg", focal=(.56, .3), top=0, tsize=112),
    dict(kind="tabella", label="Collepasso · 13 dicembre", title="Il Cozzu’s Team al traguardo", rows=team, img=f"{A}/partenza.jpg"),
    dict(kind="athlete", label="Salento Half Marathon · 21,1 km", name="Oliver Jr", cat="COZZU’S TEAM", time="1h20'34\"",
         img=f"{A}/oliver.jpg", focal=(.5, .2), top=0),
    dict(kind="athlete", label="Salento Half Marathon · 21,1 km", name="Salvatore Marini", cat="COZZU’S TEAM", time="1h26'25\"",
         img=f"{A}/marini.jpg", focal=(.5, .2), top=0, tsize=104),
    dict(kind="tabella", label="Salento Half Marathon · 21,1 km", title="Gianluca e Giorgio", h=980, pos="60% 20%",
         rows=[("Gianluca Ciardo", "1h39'11\"", ""), ("Giorgio Martella", "1h35'18\"", "")], img=f"{A}/coppia.jpg"),
    dict(kind="cta", title="Bravi ragazzi. La prossima si prepara da domani", tsize=92,
         body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="44"),
]

carosello("2026-12-14-collepasso", "2026-12-14T21:50", slides,
    "@cozzu_s_team alla Salento Half Marathon 🏆🏁\n\n"
    "Ieri a Collepasso, alla 40ª edizione della mezza di casa nostra, il primo al traguardo è stato il coach: Biagio Riso in 1h12'11\".\n\n"
    "Il Cozzu’s Team all’arrivo:\n"
    "⏱️ Biagio Riso · 1h12'11\" · 1° assoluto\n"
    "⏱️ Oliver Jr · 1h20'34\"\n"
    "⏱️ Salvatore Marini @salvatore_marini1987 · 1h26'25\"\n"
    "⏱️ Giorgio Martella · 1h35'18\"\n"
    "⏱️ Gianluca Ciardo @gian_lucas · 1h39'11\"\n\n"
    "Ventuno chilometri sulle strade del Salento, col sole di dicembre. Bravi tutti 💙\n\n"
    "📸 Luigi Costantini e Giorgia Cannella\n\n"
    "Tu hai corso a Collepasso? Scrivi il tuo tempo nei commenti 👇" + CTA + "\n\n" + HT +
    " #salentohalfmarathon #collepasso #mezzamaratona #halfmarathon #cozzusteam")

salva("risultati")
