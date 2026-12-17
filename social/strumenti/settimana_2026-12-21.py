"""Settimana 21 - 27 dicembre 2026 (7 post + 28 storie)."""
from comune import *

# ------------------------------------------------------------------ POST DELLE 13:00
carosello("2026-12-21-riscaldamento", "2026-12-21T13:00", [
    dict(kind="cover", label="Allenamento", title="Il riscaldamento in 5 mosse", sub="Pochi minuti prima di correre forte", photo="00", tsize=124),
    dict(kind="point", n=1, title="Parti davvero piano", body="8–10 minuti di corsa lenta, più lenta di quanto ti viene naturale. Se oggi la corsa è tutta facile, bastano i primi minuti tranquilli.", photo="30", foot="1/5"),
    dict(kind="point", n=2, title="Muovi anche e caviglie", body="Slanci della gamba avanti e di lato, cerchi con le caviglie, qualche affondo camminato: 3–4 minuti, senza forzare.", photo="26", foot="2/5"),
    dict(kind="point", n=3, title="Stretching lungo? Dopo", body="Prima dei lavori veloci meglio il movimento. Le posizioni tenute a lungo da fermo lasciale a fine seduta o a un altro momento.", photo="18", foot="3/5"),
    dict(kind="point", n=4, title="Due o tre allunghi", body="Prima di ripetute e gare: 15–20 secondi in progressione, sciolti, con recupero camminando. Così il primo tratto veloce non è uno shock.", photo="10", foot="4/5"),
    dict(kind="point", n=5, title="Più fa freddo, più dura", body="D’inverno aggiungi 5 minuti e tieni addosso uno strato in più. Toglilo solo quando ti senti caldo.", photo="11", foot="5/5"),
    dict(kind="cta", title="La seduta comincia dal primo passo lento", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="28", tsize=96,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un fisioterapista."),
], "Il riscaldamento in 5 mosse 🔥🏃\n\n"
   "1️⃣ 8–10 minuti di corsa davvero lenta\n"
   "2️⃣ Anche e caviglie: slanci, cerchi, affondi camminati\n"
   "3️⃣ Lo stretching lungo da fermo lascialo a dopo\n"
   "4️⃣ Prima di ripetute e gare, 2–3 allunghi sciolti\n"
   "5️⃣ Più fa freddo, più il riscaldamento dura\n\n"
   "Tu quanto ti scaldi prima delle ripetute? Sii sincero 👇" + ORIENT + CTA + "\n\n" + HT + " #riscaldamento #ripetute #mobilità")

video("2026-12-22-appoggio", "2026-12-22T13:00", [
    dict(clip=clip(2), start=0.5, dur=3.0, vertical=True, text=dict(label="Tecnica", title="Avampiede o tallone?", tsize=120, pos="top")),
    dict(clip=clip(3), start=4.0, dur=3.4, fx=.42, text=dict(title="Quasi tutti gli amatori toccano prima di tallone", tsize=98, pos="top")),
    dict(clip=clip(10), start=1.0, dur=3.0, fx=.2, text=dict(title="E non è un errore", tsize=120, pos="top")),
    dict(clip=clip(7), start=4.0, dur=3.6, vertical=True, text=dict(title="Conta dove cade il piede", sub="Vicino al corpo, non lontano davanti a te.", tsize=108, pos="top")),
    dict(clip=clip(2), start=4.5, dur=3.4, vertical=True, text=dict(title="Cambiare di colpo?", sub="Meglio di no: polpacci e tendini lavorano molto di più.", tsize=112, pos="top")),
    dict(clip=clip(0), start=5.0, dur=3.6, fx=.4, text=dict(title="Un passo più leggero, un po’ alla volta", cta=True, pos="mid", dim=True, tsize=100)),
], "Avampiede o tallone? 👣🏃\n\n"
   "In uno studio su 936 runner in gara, al decimo chilometro quasi 9 su 10 appoggiavano prima il tallone. Non è un errore da correggere a tutti i costi.\n\n"
   "Conta di più dove cade il piede:\n"
   "🔹 vicino al corpo, non lontano davanti\n"
   "🔹 ginocchio morbido, non gamba tesa\n"
   "🔹 passi un po’ più brevi, se senti che freni\n\n"
   "Passare all’avampiede da un giorno all’altro carica molto di più polpacci e tendine d’Achille: ogni cambio di tecnica va fatto con gradualità.\n\n"
   "Tu come appoggi? 👇\n\nFonte: Larson e altri, Journal of Sports Sciences, 2011." + ORIENT + CTA + "\n\n" + HT + " #tecnicadicorsa #appoggio #avampiede",
    bpm=102, seed=22)

carosello("2026-12-23-coscia", "2026-12-23T13:00", [
    dict(kind="cover", label="Infortuni del runner · Ep. 10", title="Il dolore dietro la coscia", sub="Quando i muscoli posteriori si fanno sentire", photo="20", tsize=124),
    dict(kind="point", title="Come si presenta", body="Può essere una fitta improvvisa durante uno scatto, oppure un fastidio che cresce poco alla volta, a volte in alto vicino al gluteo e anche da seduti.", photo="57"),
    dict(kind="point", title="Perché succede", body="Spesso c’entrano ripetute veloci senza riscaldamento, muscoli posteriori poco allenati, volume o velocità aumentati troppo in fretta, stanchezza.", photo="53"),
    dict(kind="point", title="Cosa fare", body="Con una fitta fermati: non provare ad allungare forte il muscolo. Nei giorni dopo cammina se non fa male e torna a correre piano, per gradi. La velocità per ultima.", photo="15", bsize=38),
    dict(kind="point", title="Come prevenirlo", body="Forza due volte a settimana: ponte su una gamba, stacchi leggeri, scivolate con i talloni. E sempre riscaldamento prima dei lavori veloci.", photo="19"),
    dict(kind="point", title="Quando farti vedere", body="Se hai sentito uno schiocco, se compare un livido, se zoppichi, se hai formicolii lungo la gamba o se non migliora in una decina di giorni.", photo="60"),
    dict(kind="cta", title="Gambe forti, scatti più sicuri", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Con la forza dentro.", photo="34", tsize=100,
         note="Indicazioni di orientamento: non sostituiscono il parere di un professionista."),
], "Infortuni del runner · Ep. 10 — Il dolore dietro la coscia 🦵\n\n"
   "Una fitta durante uno scatto, o un fastidio che cresce poco alla volta. Nelle slide:\n"
   "📍 come si presenta\n❓ perché succede\n✅ cosa fare\n🛡️ come prevenirlo\n🚩 quando farti vedere\n\n"
   "Salvalo e giralo a chi parte forte senza scaldarsi." + ORIENT + CTA + "\n\n" + HT + " #infortuni #ischiocrurali #hamstring #prevenzione")

video("2026-12-24-obiettivo", "2026-12-24T13:00", [
    dict(clip=clip(3), start=0.0, dur=3.0, fx=.25, text=dict(label="Come funziona", title="Che gara corri nel 2027?", tsize=116, pos="top")),
    dict(clip=clip(7), start=1.5, dur=3.2, vertical=True, text=dict(title="Scegli una gara e una data", sub="5 km, 10 km, mezza o maratona.", tsize=108, pos="top")),
    dict(clip=clip(10), start=5.5, dur=3.2, fx=.2, text=dict(title="Dai i tuoi dati", sub="Tempi recenti, km a settimana, giorni liberi.", tsize=112, pos="top")),
    dict(clip=clip(2), start=2.0, dur=3.4, vertical=True, text=dict(title="Il programma parte da quella data", sub="E torna indietro fino a oggi.", tsize=104, pos="top")),
    dict(clip=clip(1), start=12.0, dur=3.2, fx=.62, text=dict(title="Il coach lo rivede e ti segue", tsize=112, pos="top")),
    dict(clip=clip(0), start=1.0, dur=3.6, fx=.4, text=dict(title="Il 2027 si prepara adesso", cta=True, pos="mid", dim=True, tsize=110)),
], "Che gara corri nel 2027? 🎯🏃\n\n"
   "Un obiettivo con una data cambia il modo di allenarsi. Con Cozzu’s Coach funziona così:\n\n"
   "1️⃣ scegli la gara: 5 km, 10 km, mezza o maratona\n"
   "2️⃣ inserisci tempi recenti, chilometri a settimana e giorni disponibili\n"
   "3️⃣ il programma è costruito sui tuoi dati, a ritroso dalla gara fino a oggi\n"
   "4️⃣ il coach lo rivede, lo modifica se serve e ti segue\n\n"
   "Cerchi un’idea? Su cozzuscoach.it/calendario trovi le gare con il conto alla rovescia.\n\n"
   "Scrivi nei commenti la gara che hai in testa 👇 E buona vigilia 🎄" + CTA + "\n\n" + HT + " #obiettivi2027 #pianodiallenamento #coachdicorsa",
    bpm=104, seed=24)

carosello("2026-12-25-gare", "2026-12-25T13:00", [
    dict(kind="cover", label="Gare del weekend", title="Domenica 27 dicembre", sub="Si corre a Otranto e a Cisternino. E buon Natale!", photo="53", tsize=120),
    dict(kind="point", title="Nel Salento", body="Alba d’Oriente\nLa Dieci Miglia di Otranto (LE)\nCirca 15 km, più una camminata non competitiva.", photo="24"),
    dict(kind="point", title="In Puglia", body="CorriCisternino\nCisternino (BR) · 10 km", photo="36"),
    dict(kind="point", title="Al Sud", body="Forio in Corsa · Forio d’Ischia (NA) · 10 km\nTrofeo Atletica Misilmeri, Memorial Rocco Chinnici · Misilmeri (PA) · 5 km", photo="44"),
    dict(kind="point", title="San Silvestro di corsa", body="Giovedì 31 dicembre:\nWe Run Rome · Roma · 10 km\nBOclassic · Bolzano · 5 km la gara amatori, con le gare élite a seguire", photo="52"),
    dict(kind="cta", title="Buon Natale e buona gara", body="Pensi già alla prossima? Il calendario è su cozzuscoach.it/calendario", photo="55", tsize=110),
], "Gare del weekend: domenica 27 dicembre 🏁🎄\n\n"
   "📍 Alba d’Oriente, La Dieci Miglia di Otranto · Otranto (LE) · circa 15 km\n"
   "📍 CorriCisternino · Cisternino (BR) · 10 km\n"
   "📍 Forio in Corsa · Forio d’Ischia (NA) · 10 km\n"
   "📍 Trofeo Atletica Misilmeri · Misilmeri (PA) · 5 km\n\n"
   "E il 31 dicembre: We Run Rome a Roma e BOclassic a Bolzano.\n\n"
   "Controlla sempre distanze, orari e iscrizioni sui siti degli organizzatori.\n\n"
   "Chi corre a Otranto? Tagga chi viene con te 👇 E buon Natale a tutti i runner 💙" + CTA + "\n\n" + HT + " #otranto #cisternino #gare #sansilvestro")

video("2026-12-26-unanno", "2026-12-26T13:00", [
    dict(clip=clip(0), start=8.0, dur=3.2, fx=.4, text=dict(title="Un anno di corsa", tsize=132, pos="top")),
    dict(clip=clip(3), start=10.0, dur=3.0, fx=.45, text=dict(title="Le mattine in cui non avevi voglia", tsize=108, pos="top")),
    dict(clip=clip(2), start=0.0, dur=3.0, vertical=True, text=dict(title="Le uscite col vento contro", tsize=112, pos="top")),
    dict(clip=clip(7), start=5.0, dur=3.2, vertical=True, text=dict(title="I chilometri fatti in compagnia", tsize=108, pos="top")),
    dict(clip=clip(10), start=12.5, dur=3.2, fx=.2, text=dict(title="Non guardare solo i tempi. Guarda quante volte sei uscito 💙", tsize=92, pos="top")),
    dict(clip=clip(1), start=20.0, dur=3.6, fx=.66, text=dict(title="Il prossimo anno parte da qui", cta=True, pos="mid", dim=True, tsize=108)),
], "Un anno di corsa 💙🏃\n\n"
   "A fine anno viene voglia di guardare i tempi: quelli migliorati e quelli no. Ma c’è un numero che dice di più: quante volte sei uscito.\n\n"
   "Quando non avevi voglia, col vento contro, dopo una giornata di lavoro. È lì che si è costruito tutto.\n\n"
   "Qual è l’uscita del 2026 che ricordi di più? Raccontala nei commenti 👇\n\n"
   "E domani buona gara a chi corre a Otranto e a Cisternino 💪" + CTA + "\n\n" + HT + " #motivazione #unannodicorsa #runnerlife",
    bpm=94, seed=26, mood="calm")

carosello("2026-12-27-settimana", "2026-12-27T13:00", [
    dict(kind="cover", label="Da salvare", title="La settimana in 5 consigli", sub="Il ripasso di tutto quello che abbiamo visto", photo="33"),
    dict(kind="point", n=1, title="Scaldati prima di correre forte", body="Corsa lenta, mobilità per anche e caviglie, due o tre allunghi. D’inverno 5 minuti in più.", photo="29", foot="1/5"),
    dict(kind="point", n=2, title="Conta dove cade il piede", body="Vicino al corpo, con il ginocchio morbido. Tallone o avampiede viene dopo.", photo="14", foot="2/5"),
    dict(kind="point", n=3, title="Fitta dietro la coscia? Fermati", body="Niente allungamenti forti a caldo. Riprendi piano e lascia la velocità per ultima.", photo="38", foot="3/5"),
    dict(kind="point", n=4, title="Scegli una gara e una data", body="Con un obiettivo sul calendario ogni settimana ha una direzione.", photo="17", foot="4/5"),
    dict(kind="point", n=5, title="Guarda quante volte sei uscito", body="Prima dei tempi viene la costanza: è il numero più bello dell’anno.", photo="46", foot="5/5"),
    dict(kind="cta", title="L’ultima settimana dell’anno inizia domani", body="Corri con un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="37", tsize=96,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un fisioterapista."),
], "La settimana in 5 consigli 📌\n\n"
   "🔥 Riscaldamento: corsa lenta, mobilità, due o tre allunghi\n"
   "👣 Appoggio: conta dove cade il piede\n"
   "🦵 Fitta dietro la coscia: fermati e riprendi piano\n"
   "🎯 Scegli una gara e una data per il 2027\n"
   "💙 Guarda quante volte sei uscito, non solo i tempi\n\n"
   "Hai corso a Otranto o a Cisternino? Raccontaci com’è andata nei commenti 👇" + ORIENT + CTA + "\n\n" + HT)

# ------------------------------------------------------------------ STORIE
giorni = ["2026-12-21", "2026-12-22", "2026-12-23", "2026-12-24", "2026-12-25", "2026-12-26", "2026-12-27"]

consigli = [  # 07:00
    ("Decidi oggi i giorni di corsa", "Settimana di feste: scegli adesso due o tre uscite e mettile dove la giornata è più libera.", "48"),
    ("Scarpe allacciate bene", "Se il piede scivola in avanti, usa anche l’ultimo foro: il tallone resta fermo senza stringere il collo del piede.", "25"),
    ("Cinque minuti per le gambe", "Prima di cena, qualche minuto di mobilità per anche e caviglie. Breve, ma fatto davvero.", "06"),
    ("Vigilia: esci al mattino", "Mezz’ora facile prima dei preparativi e la giornata può cominciare.", "58"),
    ("Buon Natale 🎄", "Oggi stai con chi ami. La corsa ti aspetta, senza fretta.", "61"),
    ("Goditi la tavola", "Uno o due pranzi di festa non cambiano la tua forma. Niente uscite “per rimediare”: si corre perché piace.", "15"),
    ("Gara o lungo? Parti piano", "I primi chilometri sembrano sempre facili. Tieni qualcosa per la fine.", "39"),
]
fatti = [  # 15:30 (venerdì: gare del weekend)
    dict(big="9h 20’", title="di luce a Tricase", body="Oggi è il solstizio d’inverno: il giorno più corto dell’anno. Da domani le giornate ricominciano ad allungarsi, pochi secondi alla volta.", photo="56", bigsize=220),
    dict(big="89%", title="appoggia di tallone", body="È la quota di runner che al decimo chilometro di gara toccava terra prima con il tallone, in uno studio del 2011 su 936 podisti.", photo="31", bigsize=240),
    dict(big="3", title="muscoli dietro la coscia", body="Bicipite femorale, semitendinoso e semimembranoso: si chiamano ischiocrurali. Piegano il ginocchio e aiutano a estendere l’anca.", photo="01", bigsize=260),
    dict(big="1990", title="Gelindo Bordin a Boston", body="Due anni dopo l’oro olimpico di Seul vince la maratona di Boston in 2:08:19, primo campione olimpico della maratona maschile a riuscirci.", photo="41", bigsize=210),
    None,
    dict(big="52 anni", title="Ron Hill", body="Il maratoneta inglese ha corso ogni giorno, almeno un miglio, per 52 anni e 39 giorni, fino al gennaio 2017. Un caso unico: per noi il riposo fa parte del piano.", photo="46", bigsize=200),
    dict(big="10.000", title="passi al giorno", body="Il numero non nasce da uno studio: viene dal nome di un contapassi giapponese degli anni ’60, il manpo-kei, “contapassi da diecimila”.", photo="40", bigsize=200),
]
gare = dict(kind="story", label="Gare del weekend", title="Domenica 27 dicembre", body="In Puglia si corre a Otranto e a Cisternino:", tsize=104, photo="52",
            items=["Alba d’Oriente · Otranto (LE) · circa 15 km", "CorriCisternino · Cisternino (BR) · 10 km",
                   "Forio in Corsa · Forio d’Ischia (NA) · 10 km", "Trofeo Misilmeri · Misilmeri (PA) · 5 km"],
            note="Il 31 dicembre: We Run Rome e BOclassic a Bolzano.\nControlla orari e iscrizioni sui siti degli organizzatori.")
allenamenti = [  # 18:30
    ("Facile + mobilità 45’", "Per cominciare bene la settimana:", ["35’ a ritmo da conversazione", "slanci della gamba, 10 per lato", "affondi camminati, 10 per gamba"], "32"),
    ("Ripetute 8 × 400 m", "Dopo 15’ di riscaldamento e 3 allunghi:", ["8 × 400 m a ritmo 5 km", "recupero 1’30” di corsa lenta", "10’ di defaticamento"], "03"),
    ("Forza per la coscia 20’", "3 serie per esercizio:", ["ponte su una gamba, 10 per lato", "stacchi leggeri a gambe semitese, 12", "scivolate con i talloni, 8", "plank, 30 secondi"], "19"),
    ("Vigilia: facile 30–40’", "Meglio al mattino o nel primo pomeriggio:", ["ritmo da conversazione", "4 allunghi sciolti, se ne hai voglia", "poi solo festa"], "35"),
    ("Riposo, o una passeggiata", "Giorno di Natale:", ["riposo senza sensi di colpa", "oppure 30–40’ di camminata in famiglia", "se domenica corri, va benissimo così"], "33"),
    ("Corsa facile 40’", "Santo Stefano tranquillo:", ["40’ a ritmo facile", "se domani gareggi: 20’ e 3 allunghi", "10’ di mobilità"], "30"),
    ("Lungo, o recupero", "Se hai gareggiato: camminata e mobilità. Altrimenti:", ["1h15’–1h30’ a ritmo facile", "acqua se superi l’ora", "poi vestiti asciutti"], "45"),
]
domani = [  # 21:00, anteprima del post del giorno dopo
    ("Avampiede o tallone?", "Il reel di tecnica: cosa conta davvero quando il piede tocca terra.", "23"),
    ("Il dolore dietro la coscia", "Ep. 10 degli infortuni del runner: cosa fare e quando farti vedere.", "18"),
    ("Che gara corri nel 2027?", "Come si costruisce un programma partendo dalla data.", "16"),
    ("Gare del weekend", "Domenica in Puglia si corre a Otranto e a Cisternino.", "54"),
    ("Un anno di corsa", "Il reel del sabato: cosa guardare prima dei tempi.", "47"),
    ("La settimana in 5 consigli", "Il ripasso da salvare.", "34"),
    ("L’ultima settimana dell’anno", "Un consiglio al mattino, un post alle 13, l’allenamento alle 18:30. Fino a San Silvestro.", "28"),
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
