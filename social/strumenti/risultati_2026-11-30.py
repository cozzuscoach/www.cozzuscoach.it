"""Post extra: Cozzu's Team ai Campionati italiani master 10 km, Porto San Giorgio, 29/11/2026.
Foto degli atleti (con consenso, confermato da Biagio il 30/11) in /tmp/cozzus/atleti: non vanno nel repository."""
from comune import *

A = f"{TMP}/atleti"
atleti = [  # (nome, categoria, tempo, personale, file, focal)
    ("Rocco Bisanti", "SM45", "34'26\"", "Personale assoluto", "bisanti.png", (.5, 0)),
    ("Emiliano Schena", "SM45", "34'50\"", "Personale assoluto", "schena.png", (.35, 0)),
    ("Salvatore Marini", "SM35", "37'36\"", "Personale assoluto", "marini.png", (.4, 0)),
    ("Gianluca Ciardo", "SM50", "44'23\"", "", "ciardo.png", (.45, .3)),
]
slides = [dict(kind="team", label="Risultati del team", title="Cozzu’s Team ai Campionati italiani master",
               sub="10 km · Porto San Giorgio · 29 novembre", tsize=100,
               imgs=[(f"{A}/riso2.png", (.53, .4)), (f"{A}/bisanti.png", (.45, .3)), (f"{A}/schena.png", (.33, .4)),
                     (f"{A}/marini.png", (.3, .35)), (f"{A}/ciardo.png", (.42, .4))])]
for i, (n, c, t, pb, f, fo) in enumerate(atleti):
    slides.append(dict(kind="athlete", label="Campionati italiani master · 10 km", name=n, cat=c, time=t, pb=pb,
                       img=f"{A}/{f}", focal=fo))
slides.append(dict(kind="athlete", label="Il coach", name="Biagio Riso", cat="SM40", time="32'47\"", pb="Personale assoluto",
                   img=f"{A}/riso2.png", focal=(.55, .2)))
slides.append(dict(kind="cta", title="Bravi ragazzi. Il prossimo obiettivo si costruisce da domani", tsize=88,
                   body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="44"))

carosello("2026-11-30-porto-san-giorgio", "2026-11-30T08:30", slides,
    "@cozzu_s_team ai Campionati italiani master 10 km 🇮🇹🏁\n\n"
    "Ieri eravamo a Porto San Giorgio per i campionati italiani master sui 10 km. Quattro personali assoluti:\n\n"
    "⏱️ Biagio Riso (SM40) · 32'47\" PB\n"
    "⏱️ Rocco Bisanti @roccobisa (SM45) · 34'26\" PB\n"
    "⏱️ Emiliano Schena (SM45) · 34'50\" PB\n"
    "⏱️ Salvatore Marini @salvatore_marini1987 (SM35) · 37'36\" PB\n"
    "⏱️ Gianluca Ciardo @gian_lucas (SM50) · 44'23\"\n\n"
    "Le uscite al freddo e al buio, settimana dopo settimana: ieri sono diventate tempi. Bravi ragazzi 💙\n\n"
    "Tu hai corso domenica? Scrivi il tuo tempo nei commenti 👇" + CTA + "\n\n" + HT +
    " #portosangiorgio #campionatiitaliani #master #10km #personalbest #cozzusteam")

salva("risultati")
