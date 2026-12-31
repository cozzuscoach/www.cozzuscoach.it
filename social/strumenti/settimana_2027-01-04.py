"""Settimana 4-10 gennaio 2027 (7 post + 28 storie)."""
from comune import *

NOTA = "Indicazioni di orientamento: non sostituiscono il parere di un medico o di un fisioterapista."

# ------------------------------------------------------------------ POST DELLE 13:00
carosello("2027-01-04-recupero", "2027-01-04T13:00", [
    dict(kind="cover", label="Recupero", title="Dopo la corsa: 5 abitudini", sub="L’allenamento continua anche quando ti fermi", photo="32", tsize=124),
    dict(kind="point", n=1, title="Non fermarti di colpo", body="Gli ultimi 5–10 minuti corrili piano o camminando. Il respiro e il cuore tornano giù con calma.", photo="40", foot="1/5"),
    dict(kind="point", n=2, title="Bevi appena rientri", body="Un bicchiere d’acqua subito, poi a piccoli sorsi nell’ora successiva. Anche d’inverno si suda.", photo="50", foot="2/5"),
    dict(kind="point", n=3, title="Un pasto vero, non tardi", body="Dopo una seduta lunga o intensa, un pasto con carboidrati e proteine entro un paio d’ore aiuta a ripartire.", photo="48", foot="3/5"),
    dict(kind="point", n=4, title="Il sonno conta più del resto", body="È di notte che il corpo si ripara. Una sera tardi ogni tanto va bene; tutte le sere no.", photo="39", foot="4/5"),
    dict(kind="point", n=5, title="Il giorno dopo, facile", body="Dopo ripetute o lungo, una corsa tranquilla o il riposo. Il lavoro duro dà frutti se gli lasci spazio.", photo="13", foot="5/5"),
    dict(kind="cta", title="Allenarsi è anche recuperare", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Con i giorni facili al posto giusto.", photo="24", tsize=104,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un nutrizionista."),
], "Dopo la corsa: 5 abitudini da salvare 🔄🏃\n\n"
   "1️⃣ Non fermarti di colpo: 5–10 minuti piano o camminando\n"
   "2️⃣ Bevi appena rientri, poi a piccoli sorsi\n"
   "3️⃣ Dopo una seduta dura, un pasto vero entro un paio d’ore\n"
   "4️⃣ Dormi: è di notte che il corpo si ripara\n"
   "5️⃣ Il giorno dopo un lavoro duro, facile o riposo\n\n"
   "Qual è la tua abitudine dopo la corsa? 👇"
   "\n\nIndicazioni di orientamento: non sostituiscono il parere di un medico o di un nutrizionista." + CTA + "\n\n" + HT + " #recupero #defaticamento #sonno")

video("2027-01-05-tangenti", "2027-01-05T13:00", [
    dict(clip=clip(0), start=1.0, dur=3.0, fx=.4, text=dict(label="Tecnica di gara", title="Il GPS ti dà 300 metri in più?", tsize=108, pos="top")),
    dict(clip=clip(3), start=2.0, dur=3.2, fx=.42, text=dict(title="Il percorso si misura sulla linea più corta", sub="Chi corre largo nelle curve aggiunge metri.", tsize=100, pos="top")),
    dict(clip=clip(2), start=1.0, dur=3.2, vertical=True, text=dict(title="Corri le tangenti", sub="Dalla curva punta dritto verso la prossima.", tsize=124, pos="top")),
    dict(clip=clip(7), start=2.0, dur=3.2, vertical=True, text=dict(title="Senza zig-zag tra i runner", sub="Ogni sorpasso largo costa qualche metro.", tsize=112, pos="top")),
    dict(clip=clip(10), start=5.0, dur=3.2, fx=.2, text=dict(title="Sempre in sicurezza", sub="Niente tagli davanti agli altri, niente marciapiedi.", tsize=116, pos="top")),
    dict(clip=clip(1), start=6.0, dur=3.6, fx=.62, text=dict(title="Corri la gara che è stata misurata", cta=True, pos="mid", dim=True, tsize=100)),
], "Il GPS segna più della distanza ufficiale? Non è (sempre) colpa del percorso 📏🏃\n\n"
   "Le gare su strada vengono misurate sulla traiettoria più corta possibile. Se nelle curve resti largo e fai zig-zag tra gli altri runner, i metri si sommano.\n\n"
   "🔹 dalla fine di una curva punta dritto all’inizio della successiva\n"
   "🔹 sorpassa senza allargarti troppo\n"
   "🔹 resta sempre sulla sede stradale e non tagliare la strada a nessuno\n\n"
   "Quanti metri in più ti ha segnato l’orologio nell’ultima gara? 👇" + CTA + "\n\n" + HT + " #tecnicadicorsa #garasustrada #tangenti",
    bpm=102, seed=5)

carosello("2027-01-06-crampi", "2027-01-06T13:00", [
    dict(kind="cover", label="Infortuni del runner · Ep. 12", title="I crampi", sub="Perché arrivano, cosa fare subito e come prevenirli", photo="21", tsize=140),
    dict(kind="point", title="Come si presentano", body="Una contrazione improvvisa, involontaria e dolorosa, spesso al polpaccio o dietro la coscia. Di solito passa in pochi secondi o minuti.", photo="60", bsize=38),
    dict(kind="point", title="Perché succede", body="Le cause non sono del tutto chiare. Spesso arrivano col muscolo stanco: ritmo più alto del solito, gara più lunga degli allenamenti, partenza troppo veloce.", photo="57", bsize=38),
    dict(kind="point", title="Cosa fare", body="Rallenta o fermati e allunga il muscolo con dolcezza, senza strappi. Quando passa, riparti piano. Se torna, cammina.", photo="18", bsize=38),
    dict(kind="point", title="Come prevenirli", body="Allenati anche al ritmo che vuoi tenere in gara, aumenta i chilometri per gradi, parti con giudizio e bevi secondo la sete nelle uscite lunghe.", photo="45", bsize=38),
    dict(kind="point", title="Quando farti vedere", body="Crampi frequenti anche a riposo o di notte, debolezza, gonfiore o dolore al polpaccio che non passa, crampi comparsi con un nuovo farmaco.", photo="06", bsize=38),
    dict(kind="cta", title="Un crampo è un segnale, non un nemico", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="29", tsize=100, note=NOTA),
], "Infortuni del runner · Ep. 12 — I crampi ⚡🦵\n\n"
   "Chi ne ha preso uno al 15° km di una mezza lo sa: ti fermano sul posto. Nelle slide:\n"
   "📍 come si presentano\n❓ perché succede\n✅ cosa fare subito\n🛡️ come prevenirli\n🚩 quando farti vedere\n\n"
   "Ti è mai venuto un crampo in gara? Dove? 👇\n\n" + NOTA + CTA + "\n\n" + HT + " #infortuni #crampi #prevenzione")

video("2027-01-07-sera", "2027-01-07T13:00", [
    dict(clip=clip(1), start=1.0, dur=3.0, fx=.45, text=dict(label="Come funziona", title="Hai dormito male?", tsize=128, pos="top")),
    dict(clip=clip(7), start=0.5, dur=3.2, vertical=True, text=dict(title="Lo scrivi nel check-in del mattino", sub="Sonno, frequenza a riposo, HRV, sensazioni.", tsize=108, pos="top")),
    dict(clip=clip(3), start=8.0, dur=3.2, fx=.45, text=dict(title="La sera i dati si confrontano con la tua media", tsize=96, pos="top")),
    dict(clip=clip(2), start=6.0, dur=3.2, vertical=True, text=dict(title="Se qualcosa non torna", sub="Al coach arriva una proposta per la seduta di domani.", tsize=116, pos="top")),
    dict(clip=clip(0), start=12.0, dur=3.2, fx=.4, text=dict(title="Decide sempre il coach", sub="Più corta, più facile, o com’era.", tsize=120, pos="top")),
    dict(clip=clip(10), start=9.0, dur=3.6, fx=.2, text=dict(title="Un programma che ti ascolta", cta=True, pos="mid", dim=True, tsize=112)),
], "Il programma non è scritto nella pietra 🌙📲\n\n"
   "Ogni mattina, nel diario, registri come hai dormito, la frequenza a riposo, l’HRV e le sensazioni.\n\n"
   "Ogni sera questi dati vengono confrontati con la tua media. Se qualcosa non torna, per esempio dopo una notte di sonno scarso, al coach arriva una proposta di modifica per la seduta del giorno dopo.\n\n"
   "Decide sempre lui: accorciarla, renderla più facile o lasciarla com’è.\n\n"
   "Ti è mai capitato di fare una seduta dura dopo una notte in bianco? 👇" + CTA + "\n\n" + HT + " #coachdicorsa #sonno #hrv",
    bpm=100, seed=7, mood="calm")

carosello("2027-01-08-gara-obiettivo", "2027-01-08T13:00", [
    dict(kind="cover", label="Nessuna gara nel weekend", title="Scegli la gara di primavera", sub="5 domande prima di iscriverti", photo="43", tsize=120),
    dict(kind="point", n=1, title="Quale distanza?", body="5 km, 10 km, mezza o maratona: scegli quella che ti incuriosisce e che sei pronto a preparare, non quella che fanno gli altri.", photo="44", foot="1/5"),
    dict(kind="point", n=2, title="Quante settimane hai?", body="Più la gara è lunga, più tempo serve per arrivarci bene. Conta le settimane da oggi e sii onesto con la tua agenda.", photo="16", foot="2/5"),
    dict(kind="point", n=3, title="Che clima troverai?", body="Ad aprile e maggio al Sud può già fare caldo. Partenza al mattino e percorso in parte all’ombra fanno la differenza.", photo="33", foot="3/5"),
    dict(kind="point", n=4, title="Vicina o lontana?", body="Una gara a casa è comoda. Una in trasferta è una festa, ma mette in conto viaggio, sonno e cena fuori.", photo="42", foot="4/5"),
    dict(kind="point", n=5, title="Una gara di prova?", body="Prima dell’obiettivo, una gara più corta ti fa provare ritmo, colazione e scarpe.", photo="54", foot="5/5"),
    dict(kind="cta", title="Scelta la gara, il resto è metodo", body="Trovi le date su cozzuscoach.it/calendario. Il programma è costruito sui tuoi dati, rivisto e seguito dal coach.", photo="57", tsize=100),
], "Questo weekend il calendario è fermo: è il momento giusto per scegliere la gara di primavera 🗓️🏁\n\n"
   "5 domande prima di iscriverti:\n"
   "1️⃣ Quale distanza ti va davvero di preparare?\n"
   "2️⃣ Quante settimane hai da qui alla gara?\n"
   "3️⃣ Che clima troverai quel giorno?\n"
   "4️⃣ Gara vicina o trasferta?\n"
   "5️⃣ Fai prima una gara di prova più corta?\n\n"
   "Le date sono su cozzuscoach.it/calendario.\n\n"
   "Tu hai già scelto? Scrivi la tua gara nei commenti 👇" + CTA + "\n\n" + HT + " #gare2027 #maratona #mezzamaratona #obiettivi")

video("2027-01-09-dieci-minuti", "2027-01-09T13:00", [
    dict(clip=clip(1), start=10.0, dur=3.0, fx=.62, text=dict(title="Fa freddo. Il divano chiama.", tsize=116, pos="top")),
    dict(clip=clip(2), start=8.0, dur=3.0, vertical=True, text=dict(title="I primi 10 minuti mentono", tsize=124, pos="top")),
    dict(clip=clip(0), start=5.0, dur=3.0, fx=.4, text=dict(title="Gambe dure, fiato corto", tsize=124, pos="top")),
    dict(clip=clip(7), start=4.0, dur=3.0, vertical=True, text=dict(title="Poi il corpo si scalda", tsize=124, pos="top")),
    dict(clip=clip(3), start=11.0, dur=3.2, fx=.45, text=dict(title="E la corsa diventa quella che ricordi", tsize=108, pos="top")),
    dict(clip=clip(10), start=1.0, dur=3.0, fx=.2, text=dict(title="Dagli 10 minuti, non un’ora 💙", tsize=112, pos="top")),
    dict(clip=clip(1), start=20.0, dur=3.6, fx=.62, text=dict(title="Esci e basta", cta=True, pos="mid", dim=True, tsize=124)),
], "I primi 10 minuti mentono 💙🏃\n\n"
   "Gennaio, mattina, freddo. Le gambe sono dure, il fiato è corto e ti chiedi perché sei uscito.\n\n"
   "Poi il corpo si scalda, il passo si scioglie e la corsa torna quella che ricordi.\n\n"
   "La prossima volta che non hai voglia, non prometterti un’ora: promettiti 10 minuti. Quasi sempre, poi, continui.\n\n"
   "Chi è uscito oggi nonostante il freddo? 👇" + CTA + "\n\n" + HT + " #motivazione #correreinverno #costanza",
    bpm=96, seed=9, mood="calm")

carosello("2027-01-10-settimana", "2027-01-10T13:00", [
    dict(kind="cover", label="Da salvare", title="La settimana in 5 consigli", sub="Il ripasso di tutto quello che abbiamo visto", photo="28"),
    dict(kind="point", n=1, title="Dopo la corsa", body="Defatica, bevi, un pasto vero e una corsa facile il giorno dopo un lavoro duro.", photo="02", foot="1/5"),
    dict(kind="point", n=2, title="Corri le tangenti", body="In gara punta dritto da una curva all’altra: il percorso è misurato sulla linea più corta.", photo="53", foot="2/5"),
    dict(kind="point", n=3, title="Crampo? Rallenta", body="Allunga con dolcezza e riparti piano. In gara, parti con giudizio.", photo="01", foot="3/5"),
    dict(kind="point", n=4, title="Il sonno entra nel piano", body="Una notte storta può cambiare la seduta di domani. Decide il coach.", photo="58", foot="4/5"),
    dict(kind="point", n=5, title="10 minuti, non un’ora", body="Quando non hai voglia, promettiti solo l’inizio.", photo="11", foot="5/5"),
    dict(kind="cta", title="Una settimana alla volta", body="Corri con un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="56", tsize=104, note=NOTA),
], "La settimana in 5 consigli 📌\n\n"
   "🔄 Dopo la corsa: defatica, bevi, mangia, giorno dopo facile\n"
   "📏 In gara corri le tangenti\n"
   "⚡ Crampo? Rallenta e allunga con dolcezza\n"
   "🌙 Il sonno entra nel programma\n"
   "💙 Quando non hai voglia, promettiti 10 minuti\n\n"
   "Salvalo per ripassarlo prima della prossima uscita.\n\n" + NOTA + CTA + "\n\n" + HT)

# ------------------------------------------------------------------ STORIE
giorni = ["2027-01-04", "2027-01-05", "2027-01-06", "2027-01-07", "2027-01-08", "2027-01-09", "2027-01-10"]

consigli = [  # 07:00
    ("Gli ultimi minuti, piano", "Chiudi ogni corsa con 5–10 minuti tranquilli o di camminata. Non fermarti di colpo.", "30"),
    ("Il GPS non è un metro", "In gara l’orologio segna spesso qualche metro in più: è la traiettoria, non il percorso sbagliato.", "41"),
    ("Prova il ritmo gara", "Ogni tanto inserisci qualche tratto al ritmo che vuoi tenere in gara: il muscolo si abitua.", "26"),
    ("A letto alla stessa ora", "Orari regolari aiutano il sonno più di una notte lunga ogni tanto.", "61"),
    ("Una maglia da lasciare al via", "Gara col freddo? Una maglia vecchia sopra, da togliere alla partenza. Ti scalda nell’attesa.", "55"),
    ("Una novità alla volta", "Scarpe, orario, ritmo: cambiane una per volta. Così capisci cosa funziona.", "35"),
    ("Lungo in campagna? Avvisa", "Su percorsi isolati porta il telefono e di’ a qualcuno il giro e l’orario di rientro.", "36"),
]
fatti = [  # 15:30
    dict(big="246 km", title="la Spartathlon", body="Si corre dal 1983 da Atene a Sparta, sulle tracce di Fidippide, con un tempo limite di 36 ore.", photo="47", bigsize=200),
    dict(big="1 m al km", title="di margine", body="Le gare su strada certificate si misurano sulla traiettoria più corta, aggiungendo 1 metro ogni chilometro: 42 metri in più in maratona.", photo="44", bigsize=170),
    dict(big="1982–84", title="Alberto Cova", body="Oro nei 10.000 metri agli Europei di Atene 1982, ai primi Mondiali di Helsinki 1983 e alle Olimpiadi di Los Angeles 1984.", photo="04", bigsize=190),
    dict(big="7 ore", title="o più a notte", body="È il sonno raccomandato per un adulto da American Academy of Sleep Medicine e Sleep Research Society (2015).", photo="39", bigsize=220),
    dict(big="1%", title="di pendenza", body="Sul tapis roulant manca la resistenza dell’aria: secondo uno studio di Jones e Doust (1996), una pendenza dell’1% la compensa.", photo="20", bigsize=230),
    dict(big="1904", title="la maratona di St. Louis", body="Fred Lorz tagliò il traguardo per primo, ma aveva fatto parte del percorso in auto. Fu squalificato: l’oro andò a Thomas Hicks.", photo="45", bigsize=220),
    dict(big="1981", title="la prima Maratona di Londra", body="Si corse il 29 marzo 1981. Oggi è una delle sei grandi maratone del circuito World Marathon Majors.", photo="43", bigsize=220),
]
allenamenti = [  # 18:30
    ("Facile 40’ + defaticamento", "Per ripartire bene la settimana:", ["30’ a ritmo da conversazione", "5’ di camminata", "5’ di mobilità per anche e caviglie"], "40"),
    ("Piramide 1-2-3-2-1’", "Dopo 15’ di riscaldamento:", ["1’ · 2’ · 3’ · 2’ · 1’ svelti", "recupero di corsa lenta, uguale al tratto svelto", "10’ di defaticamento"], "03"),
    ("Forza a corpo libero 20’", "Epifania: 3 giri a casa", ["squat, 12", "affondi, 8 per gamba", "ponte per i glutei, 12", "plank, 30 secondi"], "19"),
    ("Medio 3 × 10’", "Dopo 15’ facili:", ["3 × 10’ a ritmo medio, comodo ma deciso", "3’ di corsa lenta tra un tratto e l’altro", "10’ di defaticamento"], "31"),
    ("Corsa facile 30’, o riposo", "Domani si corre di nuovo:", ["30’ a ritmo da conversazione", "oppure riposo", "10’ di mobilità prima di dormire"], "17"),
    ("Allunghi in salita 40’", "Trova una salita breve:", ["30’ facili", "6 × 15” in salita, decisi ma sciolti", "ritorno al passo, poi 5’ piano"], "35"),
    ("Il lungo", "Ritmo da conversazione:", ["1h–1h30’ in base al livello", "colazione leggera 2 ore prima", "acqua se superi l’ora"], "33"),
]
domani = [  # 21:00, anteprima del post del giorno dopo
    ("Il GPS ti dà metri in più?", "Il reel di tecnica: corri le tangenti.", "42"),
    ("I crampi", "Ep. 12 degli infortuni del runner: cosa fare subito e come prevenirli.", "21"),
    ("Hai dormito male?", "Come un brutto check-in può cambiare la seduta del giorno dopo.", "58"),
    ("La gara di primavera", "5 domande prima di iscriverti.", "41"),
    ("I primi 10 minuti mentono", "Il reel del sabato, per le mattine fredde.", "11"),
    ("La settimana in 5 consigli", "Il ripasso da salvare.", "13"),
    ("Si riparte", "Lunedì alle 13 il nuovo carosello da salvare. Buona settimana di corsa.", "28"),
]
for g, (t, b, ph), f, (ta, ba, it, pa), (tn, bn, pn) in zip(giorni, consigli, fatti, allenamenti, domani):
    storia(f"{g}-0700-consiglio", f"{g}T07:00", dict(kind="story", label="Consiglio del giorno", title=t, body=b, photo=ph))
    storia(f"{g}-1530-lo-sapevi", f"{g}T15:30", dict(kind="story", label="Lo sapevi?", **f))
    storia(f"{g}-1830-allenamento", f"{g}T18:30", dict(kind="story", label="Allenamento di oggi", title=ta, body=ba, items=it, note="Esempio: adattalo al tuo livello.", photo=pa))
    storia(f"{g}-2100-domani", f"{g}T21:00", dict(kind="story", label="Domani alle 13", title=tn, body=bn, photo=pn))

salva("settimana")
