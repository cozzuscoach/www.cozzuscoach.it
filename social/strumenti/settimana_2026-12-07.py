"""Settimana 7 - 13 dicembre 2026 (7 post + 28 storie)."""
from comune import *

# ------------------------------------------------------------------ POST DELLE 13:00
carosello("2026-12-07-scarpe", "2026-12-07T13:00", [
    dict(kind="cover", label="Attrezzatura", title="Scarpe da corsa: 5 cose da sapere", sub="Prima di cambiarle (o di metterle sotto l’albero)", photo="57", tsize=112),
    dict(kind="point", n=1, title="Contano i chilometri, non i mesi", body="Molti runner le cambiano tra i 600 e gli 800 km. Più dei numeri contano i segnali: suola liscia, intersuola schiacciata, nuovi fastidi alle gambe.", photo="23", foot="1/5"),
    dict(kind="point", n=2, title="Provale nel pomeriggio", body="Durante il giorno il piede si gonfia un po’. Provale con le calze da corsa e lascia circa un dito di spazio in punta.", photo="08", foot="2/5"),
    dict(kind="point", n=3, title="Prima di tutto la comodità", body="La scarpa giusta è quella in cui ti senti bene dal primo passo. Il colore e la moda vengono dopo.", photo="25", foot="3/5"),
    dict(kind="point", n=4, title="Nuove? Introducile a gradi", body="Alternale con quelle vecchie per 2–3 settimane. Il primo lungo e la gara solo dopo averle provate.", photo="31", foot="4/5"),
    dict(kind="point", n=5, title="Due paia, se puoi", body="Alternare due modelli fa asciugare meglio le scarpe d’inverno e varia un po’ il lavoro di piedi e gambe.", photo="14", foot="5/5"),
    dict(kind="cta", title="Le scarpe giuste aiutano. Il carico giusto di più", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="46", tsize=96),
], "Scarpe da corsa: 5 cose da sapere 👟🏃\n\n"
   "1️⃣ Contano i chilometri, non i mesi: guarda suola, intersuola e i fastidi nuovi\n"
   "2️⃣ Provale nel pomeriggio, con le calze da corsa, un dito di spazio in punta\n"
   "3️⃣ Prima la comodità, poi il colore\n"
   "4️⃣ Nuove? Alternale alle vecchie per 2–3 settimane\n"
   "5️⃣ Due paia da alternare, se puoi\n\n"
   "Quanti chilometri hanno le tue scarpe adesso? Scrivilo nei commenti 👇" + CTA + "\n\n" + HT + " #scarpedarunning #attrezzatura")

video("2026-12-08-discesa", "2026-12-08T13:00", [
    dict(clip=clip(3), start=1.5, dur=3.0, fx=.42, text=dict(label="Tecnica", title="In discesa ti bruciano le gambe?", tsize=100, pos="top")),
    dict(clip=clip(2), start=9.0, dur=3.4, vertical=True, text=dict(title="Non frenare sui talloni", sub="Ogni frenata la pagano i quadricipiti.", tsize=104, pos="top")),
    dict(clip=clip(10), start=2.0, dur=3.4, fx=.5, text=dict(title="Passi corti e veloci", sub="Il piede atterra sotto il corpo.", tsize=108, pos="top")),
    dict(clip=clip(7), start=6.0, dur=3.4, vertical=True, text=dict(title="Busto appena in avanti", sub="Segui la pendenza, non opporti.", tsize=104, pos="top")),
    dict(clip=clip(1), start=6.0, dur=3.2, fx=.45, text=dict(title="Braccia un po’ più larghe per l’equilibrio", tsize=96, pos="top")),
    dict(clip=clip(3), start=11.0, dur=3.6, fx=.45, text=dict(title="Scendi leggero", cta=True, pos="mid", dim=True, tsize=110)),
], "Correre in discesa senza distruggere le gambe ⛰️🏃\n\n"
   "In discesa la tentazione è frenare. Ma ogni appoggio sul tallone, con la gamba tesa davanti al corpo, scarica la frenata sui quadricipiti: per questo il giorno dopo fanno male.\n\n"
   "👣 passi corti e frequenti, piede sotto il corpo\n"
   "↘️ busto appena in avanti, seguendo la pendenza\n"
   "👐 braccia un po’ più larghe per l’equilibrio\n"
   "👀 sullo sterrato guarda 2–3 metri davanti, non i piedi\n\n"
   "Se la discesa è ripida o bagnata, rallenta pure: prima di tutto sicuro." + CTA + "\n\n" + HT + " #tecnicadicorsa #discesa #trailrunning",
    bpm=104, seed=16)

carosello("2026-12-09-caviglia", "2026-12-09T13:00", [
    dict(kind="cover", label="Infortuni del runner · Ep. 8", title="La distorsione di caviglia", sub="Una buca, un tombino, un piede che si gira", photo="01", tsize=118),
    dict(kind="point", title="Come succede", body="Il piede si gira verso l’interno e i legamenti all’esterno della caviglia si allungano troppo. Dolore, gonfiore e a volte un livido nei giorni dopo.", photo="14"),
    dict(kind="point", title="Cosa fare subito", body="Fermati: non finire l’uscita correndo. Nei primi giorni caviglia sollevata quando sei seduto, una fascia compressiva e movimento leggero, entro il dolore.", photo="06"),
    dict(kind="point", title="Il ritorno alla corsa", body="Prima cammini senza zoppicare, poi provi a saltellare sul posto senza dolore. Solo allora corsa breve, su terreno piano, e si allunga con calma.", photo="40"),
    dict(kind="point", title="Come prevenirla", body="Esercizi di equilibrio su una gamba, polpacci forti, attenzione a foglie bagnate e buche. E al buio sempre una luce per vedere dove metti i piedi.", photo="18"),
    dict(kind="point", title="Quando farti vedere", body="Se non riesci a caricare il piede e fare qualche passo, se premendo sull’osso fa molto male, con gonfiore importante o se la caviglia “cede” spesso.", photo="29"),
    dict(kind="cta", title="Caviglie forti, uscite più serene", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Con la forza dentro.", photo="35", tsize=100,
         note="Indicazioni di orientamento: non sostituiscono il parere di un professionista."),
], "Infortuni del runner · Ep. 8 — La distorsione di caviglia 🦶\n\n"
   "Basta una buca, un tombino o una foglia bagnata. Nelle slide:\n"
   "📍 come succede\n🧊 cosa fare subito\n🏃 come tornare a correre\n🛡️ come prevenirla\n🚩 quando farti vedere\n\n"
   "Salvalo e giralo a chi corre con te al buio." + ORIENT + CTA + "\n\n" + HT + " #infortuni #distorsione #caviglia #prevenzione")

video("2026-12-10-diario", "2026-12-10T13:00", [
    dict(clip=clip(1), start=14.0, dur=3.0, fx=.45, text=dict(label="Come funziona", title="Dove finisce il tuo allenamento?", tsize=100, pos="top")),
    dict(clip=clip(7), start=0.5, dur=3.4, vertical=True, text=dict(title="Nel diario, ripetuta per ripetuta", sub="Tempi e recuperi, accanto al ritmo previsto.", tsize=100, pos="top")),
    dict(clip=clip(3), start=3.0, dur=3.2, fx=.4, text=dict(title="Anche forza, bici e nuoto", sub="In palestra o a casa.", tsize=108, pos="top")),
    dict(clip=clip(2), start=5.5, dur=3.4, vertical=True, text=dict(title="Il check-in del mattino", sub="Sonno, frequenza a riposo, sensazioni.", tsize=104, pos="top")),
    dict(clip=clip(10), start=10.0, dur=3.4, fx=.5, text=dict(title="Il coach legge gli stessi dati", sub="E decide con te come andare avanti.", tsize=100, pos="top")),
    dict(clip=clip(0), start=6.0, dur=3.6, fx=.4, text=dict(title="Ogni uscita conta", cta=True, pos="mid", dim=True, tsize=110)),
], "Dove finisce il tuo allenamento? 📒🏃\n\n"
   "Nel diario dell’app Cozzu’s Coach registri:\n"
   "⏱️ le uscite di corsa, ripetuta per ripetuta, con i recuperi e il confronto con il ritmo previsto\n"
   "🏋️ la forza in palestra o a casa, la bici e il nuoto\n"
   "🌅 il check-in del mattino: sonno, frequenza a riposo, HRV, sensazioni\n"
   "🍽️ i pasti, con il calcolo dei nutrienti\n\n"
   "Il coach guarda gli stessi dati e decide con te come andare avanti, seduta dopo seduta." + CTA + "\n\n" + HT + " #pianodiallenamento #coachdicorsa #diariodiallenamento",
    bpm=96, seed=17)

carosello("2026-12-11-gare", "2026-12-11T13:00", [
    dict(kind="cover", label="Gare del weekend", title="Domenica 13 dicembre", sub="Si corre nel Salento: Salento Half Marathon a Collepasso", photo="43", tsize=120),
    dict(kind="point", title="In Puglia", body="Salento Half Marathon\nCollepasso (LE) · 21,1 km\nLa mezza di casa nostra, a mezz’ora da Tricase.", photo="53"),
    dict(kind="point", title="Al Sud", body="Fatica di Ercole · Policoro (MT) · 21,1 km\nNaturosa Half Marathon · Catania · 21,1 km\nNaturosa Catania Marathon · 42,2 km", photo="54"),
    dict(kind="point", title="In Italia", body="Roma Urbs Mundi · Roma · 10 km\nMaratona di Reggio Emilia · 42,2 km\nMezza Maratona del Tricolore · Reggio Emilia\nInvernalissima · Bastia Umbra (PG) · 21,1 km", photo="42"),
    dict(kind="cta", title="Buona gara a chi corre domenica", body="Domenica 20 in Puglia c’è la Grandapulia 71100 Run a Foggia (10 km). Il calendario completo è su cozzuscoach.it/calendario", photo="55", tsize=98),
], "Gare del weekend: domenica 13 dicembre 🏁\n\n"
   "📍 Salento Half Marathon · Collepasso (LE) · 21,1 km\n"
   "📍 Fatica di Ercole · Policoro (MT) · 21,1 km\n"
   "📍 Naturosa Half Marathon e Naturosa Catania Marathon · Catania\n"
   "📍 Roma Urbs Mundi · Roma · 10 km\n"
   "📍 Maratona di Reggio Emilia e Mezza Maratona del Tricolore · Reggio Emilia\n"
   "📍 Invernalissima · Bastia Umbra (PG) · 21,1 km\n\n"
   "Domenica 20 in Puglia: Grandapulia 71100 Run a Foggia, 10 km.\n\n"
   "Controlla sempre orari e iscrizioni sui siti degli organizzatori. Calendario completo su cozzuscoach.it/calendario\n\n"
   "Chi corre a Collepasso? Scrivilo nei commenti e tagga chi viene con te 👇" + CTA + "\n\n" + HT + " #salentohalfmarathon #collepasso #mezzamaratona #lecce")

video("2026-12-12-fiducia", "2026-12-12T13:00", [
    dict(clip=clip(0), start=13.0, dur=3.2, fx=.4, text=dict(title="Domani c’è la gara", tsize=116, pos="top")),
    dict(clip=clip(7), start=2.0, dur=3.0, vertical=True, text=dict(title="Il lavoro è già fatto", tsize=116, pos="top")),
    dict(clip=clip(3), start=6.0, dur=3.2, fx=.45, text=dict(title="Le uscite al buio, i lunghi, le ripetute", tsize=100, pos="top")),
    dict(clip=clip(2), start=11.5, dur=3.0, vertical=True, text=dict(title="Stasera non serve aggiungere niente", tsize=104, pos="top")),
    dict(clip=clip(10), start=13.5, dur=3.2, fx=.5, text=dict(title="Parti piano. Fidati. Goditela 💙", tsize=100, pos="top")),
    dict(clip=clip(1), start=20.0, dur=3.6, fx=.45, text=dict(title="Corri con un piano", cta=True, pos="mid", dim=True, tsize=110)),
], "Il lavoro è già fatto 💙🏁\n\n"
   "La sera prima della gara viene voglia di fare ancora qualcosa: un ultimo allenamento, una prova di ritmo. Non serve. "
   "Le uscite al buio, i lunghi della domenica, le ripetute quando non avevi voglia: è tutto già nelle gambe.\n\n"
   "Domani parti piano, fidati della preparazione e goditela.\n\n"
   "Buona Salento Half Marathon a chi corre a Collepasso, e buona gara a Policoro, Catania, Roma e Reggio Emilia 💪" + CTA + "\n\n" + HT + " #motivazione #salentohalfmarathon #pregara",
    bpm=100, seed=18)

carosello("2026-12-13-settimana", "2026-12-13T13:00", [
    dict(kind="cover", label="Da salvare", title="La settimana in 5 consigli", sub="Il ripasso di tutto quello che abbiamo visto", photo="32"),
    dict(kind="point", n=1, title="Scarpe: guarda i segnali", body="Suola liscia, intersuola schiacciata, fastidi nuovi. Quelle nuove si alternano alle vecchie per 2–3 settimane.", photo="08", foot="1/5"),
    dict(kind="point", n=2, title="In discesa non frenare", body="Passi corti e frequenti, piede sotto il corpo, busto appena in avanti.", photo="28", foot="2/5"),
    dict(kind="point", n=3, title="Caviglia girata? Fermati", body="Non finire l’uscita correndo. Se non riesci a caricare il piede o l’osso fa molto male, fatti vedere.", photo="06", foot="3/5"),
    dict(kind="point", n=4, title="Ogni uscita nel diario", body="Ripetute, recuperi, forza, sonno: i dati di oggi aiutano a decidere la seduta di domani.", photo="16", foot="4/5"),
    dict(kind="point", n=5, title="La vigilia non si recupera niente", body="Il lavoro è già fatto. Riposo o pochi minuti facili, poi si parte piano.", photo="45", foot="5/5"),
    dict(kind="cta", title="Una nuova settimana inizia domani", body="Corri con un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="24",
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un fisioterapista."),
], "La settimana in 5 consigli 📌\n\n"
   "👟 Scarpe: contano i segnali, non i mesi\n"
   "⛰️ Discesa: passi corti, niente frenate sui talloni\n"
   "🦶 Caviglia girata: fermati e, se serve, fatti vedere\n"
   "📒 Diario: ogni uscita aiuta a decidere la prossima\n"
   "💙 Vigilia: il lavoro è già fatto\n\n"
   "Hai corso a Collepasso o altrove? Raccontaci com’è andata nei commenti 👇" + ORIENT + CTA + "\n\n" + HT)

# ------------------------------------------------------------------ STORIE
giorni = ["2026-12-07", "2026-12-08", "2026-12-09", "2026-12-10", "2026-12-11", "2026-12-12", "2026-12-13"]

consigli = [  # 07:00
    ("Segna i chilometri delle scarpe", "Annota quando hai iniziato a usarle: ti accorgerai prima di quando è ora di cambiarle.", "60"),
    ("Giorno di festa? Corri al mattino", "Esci prima di pranzo: l’uscita è fatta e il resto della giornata è tutto per la famiglia.", "22"),
    ("Guarda dove metti i piedi", "Foglie bagnate, tombini e buche: d’inverno la strada è più insidiosa. Al buio sempre con una luce.", "51"),
    ("Il recupero fa parte della ripetuta", "Se lo accorci troppo, la ripetuta dopo peggiora. Rispetta quello del programma.", "03"),
    ("Pettorale e borsa il giorno prima", "Documenti, chip, spille, scarpe e cambio asciutto: tutto pronto, niente corse dell’ultimo minuto.", "54"),
    ("Vigilia: testa tranquilla", "Riposo o pochi minuti facili, cena semplice, a letto presto. Domani parti più piano di quanto vorresti.", "58"),
    ("Piove alla partenza?", "Un vecchio k-way o un sacco con i buchi per testa e braccia: ti tiene caldo fino al via, poi lo lasci.", "11"),
]
fatti = [  # 15:30 (venerdì: gare del weekend)
    dict(big="1971", title="Bill Bowerman", body="L’allenatore dell’Università dell’Oregon versa la gomma nella piastra per waffle di casa: nasce una suola più leggera e con più presa.", photo="31", bigsize=210),
    dict(big="100 km", title="Il Passatore", body="Dal 1973 si corre da Firenze a Faenza attraversando l’Appennino. È una delle ultramaratone su strada più conosciute al mondo.", photo="36", bigsize=200),
    dict(big="3", title="legamenti", body="Tanti ne ha l’esterno della caviglia. Nelle distorsioni il più colpito è il primo davanti: il peroneo-astragalico anteriore.", photo="01", bigsize=260),
    dict(big="1975", title="Eric Banister", body="Il fisiologo canadese propone di misurare il carico di un allenamento combinando durata e frequenza cardiaca. È l’idea alla base del carico di allenamento di oggi.", photo="17", bigsize=210),
    None,
    dict(big="1984", title="Orlando Pizzolato", body="Il vicentino vince la maratona di New York, e si ripete l’anno dopo, nel 1985. Due vittorie consecutive nella maratona più famosa del mondo.", photo="57", bigsize=210),
    dict(big="9", title="vittorie a New York", body="Sono quelle della norvegese Grete Waitz nella maratona di New York, tra il 1978 e il 1988. Nessuno ne ha vinte di più.", photo="49", bigsize=260),
]
gare = dict(kind="story", label="Gare del weekend", title="Domenica 13 dicembre", body="Si corre nel Salento, e non solo:", tsize=104, photo="44",
            items=["Salento Half Marathon · Collepasso (LE) · 21,1 km", "Fatica di Ercole · Policoro (MT) · 21,1 km",
                   "Naturosa · Catania · 21,1 e 42,2 km", "Maratona di Reggio Emilia · 42,2 km"],
            note="Domenica 20: Grandapulia 71100 Run a Foggia.\nCalendario completo su cozzuscoach.it/calendario")
allenamenti = [  # 18:30
    ("Corsa facile 40’", "Poi 10 minuti per le caviglie:", ["ritmo da conversazione", "cerchi con la caviglia, 10 per lato", "equilibrio su una gamba, 3 × 30 secondi"], "30"),
    ("Facile con discese", "Prova quello del reel di oggi:", ["30’ di corsa facile", "4 discese leggere da 100 m, passi corti", "risali camminando, poi 5’ sciolti"], "40"),
    ("Forza per le caviglie 15’", "3 giri:", ["equilibrio su una gamba, 30 secondi", "15 sollevamenti sui talloni", "20 passi sulle punte e 20 sui talloni", "20 saltelli leggeri sul posto"], "38"),
    ("Ripetute 10 × 1’", "Dopo 15’ di riscaldamento:", ["10 × 1’ veloce ma controllato", "1’ di corsa lenta tra una e l’altra", "10’ di defaticamento"], "10"),
    ("Corsa facile 30’", "Se domenica corri:", ["tutto a ritmo facile", "3 allunghi sciolti alla fine", "prepara la borsa stasera"], "26"),
    ("Vigilia di gara", "Se domani corri:", ["riposo, oppure 15–20’ molto facili", "qualche minuto di mobilità", "cena semplice e già provata"], "56"),
    ("Dopo la gara, o il lungo", "Se hai gareggiato: 20’ di camminata e mobilità. Altrimenti:", ["1h–1h20’ tutto a ritmo facile", "acqua se superi l’ora", "poi vestiti asciutti"], "33"),
]
domani = [  # 21:00, anteprima del post del giorno dopo
    ("In discesa ti bruciano le gambe?", "Il reel di tecnica: come scendere senza frenare.", "28"),
    ("La distorsione di caviglia", "Ep. 8 degli infortuni del runner: cosa fare subito e quando farti vedere.", "14"),
    ("Dove finisce il tuo allenamento?", "Il diario dell’app: ripetute, forza, check-in del mattino.", "59"),
    ("Gare del weekend", "Domenica si corre la Salento Half Marathon a Collepasso.", "53"),
    ("Il lavoro è già fatto", "Il reel del sabato per chi corre domenica.", "55"),
    ("La settimana in 5 consigli", "Il ripasso da salvare.", "34"),
    ("Si riparte domani", "Un consiglio al mattino, un post alle 13, l’allenamento alle 18:30. Attiva le notifiche.", "13"),
]
for g, (t, b, ph), f, (ta, ba, it, pa), (tn, bn, pn) in zip(giorni, consigli, fatti, allenamenti, domani):
    storia(f"{g}-0700-consiglio", f"{g}T07:00", dict(kind="story", label="Consiglio del giorno", title=t, body=b, photo=ph))
    if f:
        storia(f"{g}-1530-lo-sapevi", f"{g}T15:30", dict(kind="story", label="Lo sapevi?", **f))
    else:
        storia(f"{g}-1530-gare", f"{g}T15:30", gare)
    storia(f"{g}-1830-allenamento", f"{g}T18:30", dict(kind="story", label="Allenamento di oggi", title=ta, body=ba, items=it, note="Esempio: adattalo al tuo livello.", photo=pa))
    storia(f"{g}-2100-domani", f"{g}T21:00", dict(kind="story", label="Domani alle 13", title=tn, body=bn, photo=pn))

salva("settimana")
