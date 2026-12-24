"""Settimana 28 dicembre 2026 - 3 gennaio 2027 (7 post + 28 storie)."""
from comune import *

# ------------------------------------------------------------------ POST DELLE 13:00
carosello("2026-12-28-pioggia", "2026-12-28T13:00", [
    dict(kind="cover", label="Sicurezza", title="Pioggia e vento: 5 regole", sub="Quando uscire, come vestirsi, dove mettere i piedi", photo="36", tsize=124),
    dict(kind="point", n=1, title="Prima guarda l’allerta", body="Pioggia e vento si corrono. Temporale, raffiche forti o allerta meteo no: sposta l’uscita, fai forza a casa o usa il tapis roulant.", photo="58", foot="1/5"),
    dict(kind="point", n=2, title="Uno strato che ripara", body="Maglia tecnica, mai cotone, e sopra un antivento leggero. Un cappellino con visiera tiene l’acqua lontana dagli occhi.", photo="51", foot="2/5"),
    dict(kind="point", n=3, title="Parti controvento", body="All’andata il vento in faccia, al ritorno alle spalle. Quando sei sudato e bagnato, l’ultima cosa che vuoi è il vento contro.", photo="22", foot="3/5"),
    dict(kind="point", n=4, title="Occhio a dove appoggi", body="Strisce pedonali, tombini, foglie e pietre lisce dei centri storici scivolano. Passo più corto in curva e in discesa.", photo="14", foot="4/5"),
    dict(kind="point", n=5, title="Appena rientri, cambiati", body="Via subito i vestiti bagnati. Le scarpe asciugale con la carta di giornale dentro, lontano dal termosifone.", photo="11", foot="5/5"),
    dict(kind="cta", title="Con la pioggia si corre. Col temporale no.", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Anche quando il meteo cambia i piani.", photo="40", tsize=92),
], "Pioggia e vento: 5 regole da salvare 🌧️🌬️🏃\n\n"
   "1️⃣ Prima guarda l’allerta: con temporale o raffiche forti l’uscita si sposta\n"
   "2️⃣ Maglia tecnica e antivento leggero, cappellino con visiera\n"
   "3️⃣ Parti controvento, torna con il vento alle spalle\n"
   "4️⃣ Occhio a strisce, tombini e pietre lisce: passo più corto in curva\n"
   "5️⃣ Appena rientri, via i vestiti bagnati\n\n"
   "Tu esci anche quando piove o aspetti che spiova? 👇" + CTA + "\n\n" + HT + " #pioggia #vento #correreinverno #sicurezza")

video("2026-12-29-sterrato", "2026-12-29T13:00", [
    dict(clip=clip(2), start=0.0, dur=3.0, vertical=True, text=dict(label="Tecnica", title="Corri anche sullo sterrato?", tsize=116, pos="top")),
    dict(clip=clip(2), start=3.5, dur=3.2, vertical=True, text=dict(title="Accorcia il passo", sub="Passi brevi e frequenti: più controllo sul terreno irregolare.", tsize=120, pos="top")),
    dict(clip=clip(3), start=1.0, dur=3.2, fx=.42, text=dict(title="Sguardo 3–4 metri avanti", sub="Vedi buche e sassi prima di arrivarci.", tsize=108, pos="top")),
    dict(clip=clip(7), start=1.0, dur=3.2, vertical=True, text=dict(title="Corri a sensazione, non a ritmo", sub="Lo stesso sforzo vale qualche secondo in più al km.", tsize=104, pos="top")),
    dict(clip=clip(2), start=7.5, dur=3.4, vertical=True, text=dict(title="Comincia con 10–15 minuti", sub="Piedi e caviglie devono abituarsi.", tsize=108, pos="top")),
    dict(clip=clip(10), start=3.0, dur=3.6, fx=.2, text=dict(title="Cambia terreno, non lo sforzo", cta=True, pos="mid", dim=True, tsize=104)),
], "Fuori dall’asfalto 🌾🏃\n\n"
   "Il Salento è pieno di stradine di campagna tra ulivi e muretti a secco. Correrci è un ottimo allenamento per piedi e caviglie, ma il passo cambia:\n\n"
   "🔹 passi più corti e frequenti\n"
   "🔹 sguardo 3–4 metri davanti a te\n"
   "🔹 corri a sensazione: sullo sterrato lo stesso sforzo vale qualche secondo in più al chilometro\n"
   "🔹 all’inizio bastano 10–15 minuti dentro una corsa facile\n\n"
   "Qual è il tuo sterrato preferito? Scrivilo nei commenti 👇" + CTA + "\n\n" + HT + " #sterrato #tecnicadicorsa #campagnasalentina",
    bpm=100, seed=29)

carosello("2026-12-30-piedi", "2026-12-30T13:00", [
    dict(kind="cover", label="Infortuni del runner · Ep. 11", title="Vesciche e unghie nere", sub="I piccoli guai del piede che fermano anche i grandi chilometri", photo="23", tsize=124),
    dict(kind="point", title="Come si presentano", body="La vescica è una bolla di liquido dove la pelle sfrega: tallone, dita, pianta. L’unghia nera è un piccolo versamento di sangue sotto l’unghia, di solito dell’alluce.", photo="25", bsize=38),
    dict(kind="point", title="Perché succede", body="Per le vesciche, sfregamento e umidità: calze di cotone, scarpe nuove, cuciture. Per l’unghia, la punta del piede che batte contro la scarpa, in discesa o con scarpe troppo corte.", photo="08", bsize=38),
    dict(kind="point", title="Cosa fare", body="Vescica piccola e intatta: lasciala stare e proteggila con un cerotto. Unghia nera senza dolore: di solito basta aspettare che ricresca. Non bucare e non strappare nulla da solo.", photo="31", bsize=38),
    dict(kind="point", title="Come prevenirle", body="Calze tecniche, scarpe con un dito di spazio davanti, unghie corte e dritte, lacci che tengono fermo il tallone. Le scarpe nuove si provano prima su uscite brevi.", photo="14", bsize=38),
    dict(kind="point", title="Quando farti vedere", body="Arrossamento che si allarga, calore, pus o febbre, dolore forte e pulsante sotto l’unghia. Con diabete o problemi di circolazione, anche per piccole ferite al piede.", photo="60", bsize=38),
    dict(kind="cta", title="Piedi in ordine, chilometri tranquilli", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="29", tsize=96,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un podologo."),
], "Infortuni del runner · Ep. 11 — Vesciche e unghie nere 🦶\n\n"
   "Sembrano piccolezze, ma possono fermarti per giorni. Nelle slide:\n"
   "📍 come si presentano\n❓ perché succede\n✅ cosa fare (e cosa non fare)\n🛡️ come prevenirle\n🚩 quando farti vedere\n\n"
   "Salvalo e giralo a chi ha appena comprato scarpe nuove." + "\n\nIndicazioni di orientamento: non sostituiscono il parere di un medico o di un podologo." + CTA + "\n\n" + HT + " #infortuni #vesciche #piedi #prevenzione")

video("2026-12-31-comincia", "2026-12-31T13:00", [
    dict(clip=clip(3), start=0.5, dur=3.0, fx=.25, text=dict(label="Come funziona", title="Vuoi cominciare nel 2027?", tsize=116, pos="top")),
    dict(clip=clip(7), start=6.0, dur=3.2, vertical=True, text=dict(title="Compila il modulo di richiesta", sub="Lo trovi nella home di cozzuscoach.it.", tsize=108, pos="top")),
    dict(clip=clip(10), start=8.0, dur=3.2, fx=.2, text=dict(title="Il coach ti contatta", sub="Parlate di obiettivi, tempi e giorni liberi.", tsize=116, pos="top")),
    dict(clip=clip(0), start=10.0, dur=3.2, fx=.4, text=dict(title="Il tuo account si attiva", sub="E l’app si installa sul telefono.", tsize=112, pos="top")),
    dict(clip=clip(2), start=10.0, dur=3.4, vertical=True, text=dict(title="Il programma è costruito sui tuoi dati", sub="Il coach lo rivede prima che tu lo veda.", tsize=100, pos="top")),
    dict(clip=clip(1), start=14.0, dur=3.6, fx=.62, text=dict(title="Il primo passo è una richiesta", cta=True, pos="mid", dim=True, tsize=104)),
], "Vuoi cominciare nel 2027? Ecco come si fa 🗓️🏃\n\n"
   "1️⃣ Compili il modulo di richiesta sulla home di cozzuscoach.it (oppure ci scrivi qui in DM)\n"
   "2️⃣ Il coach ti contatta: parlate del tuo obiettivo, dei tuoi tempi e dei giorni in cui puoi allenarti\n"
   "3️⃣ Il tuo account viene attivato e installi l’app sul telefono\n"
   "4️⃣ Scegli la gara e inserisci i tuoi dati: il programma è costruito su di te, il coach lo rivede e lo pubblica\n"
   "5️⃣ Ogni mattina alle 7 ricevi la seduta del giorno, con il perché\n\n"
   "L’accesso non è automatico: ogni richiesta la segue il coach di persona.\n\n"
   "Buon ultimo giorno dell’anno e buona corsa a chi stasera corre la San Silvestro 🎉" + CTA + "\n\n" + HT + " #sansilvestro #obiettivi2027 #coachdicorsa",
    bpm=104, seed=31)

carosello("2027-01-01-gennaio", "2027-01-01T13:00", [
    dict(kind="cover", label="Buon 2027", title="Ripartire a gennaio: 5 regole", sub="Il primo mese dell’anno, senza strafare", photo="56", tsize=120),
    dict(kind="point", n=1, title="Riparti dal facile", body="La prima settimana solo corse tranquille e qualche allungo. Ripetute e ritmi veloci possono aspettare qualche giorno.", photo="32", foot="1/5"),
    dict(kind="point", n=2, title="Non rimediare alle feste", body="Niente chilometri doppi per “recuperare”. Il volume risale per gradi, settimana dopo settimana.", photo="13", foot="2/5"),
    dict(kind="point", n=3, title="I giorni in agenda", body="Scegli adesso i giorni di corsa della settimana e trattali come appuntamenti. Quello che è scritto si salta meno.", photo="17", foot="3/5"),
    dict(kind="point", n=4, title="Una gara sul calendario", body="Una data in primavera dà una direzione a ogni uscita. Le trovi su cozzuscoach.it/calendario.", photo="53", foot="4/5"),
    dict(kind="point", n=5, title="Ascolta il mattino", body="Hai dormito poco, le gambe sono pesanti? Seduta più corta o più facile. Anche questo è allenamento.", photo="39", foot="5/5"),
    dict(kind="cta", title="Buon anno di corsa", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Dalla prima uscita del 2027.", photo="33", tsize=110),
], "Buon 2027! Ripartire a gennaio: 5 regole 🎉🏃\n\n"
   "1️⃣ Riparti dal facile: la velocità aspetta qualche giorno\n"
   "2️⃣ Niente chilometri doppi per “rimediare” alle feste\n"
   "3️⃣ Segna i giorni di corsa in agenda, come appuntamenti\n"
   "4️⃣ Metti una gara di primavera sul calendario\n"
   "5️⃣ Ascolta il mattino: se hai dormito poco, seduta più facile\n\n"
   "Qual è la tua prima uscita del 2027? Raccontala nei commenti 👇" + CTA + "\n\n" + HT + " #buonanno #gennaio #ripartenza")

video("2027-01-02-proposito", "2027-01-02T13:00", [
    dict(clip=clip(1), start=2.0, dur=3.0, fx=.45, text=dict(title="Il proposito del 2027?", tsize=120, pos="top")),
    dict(clip=clip(0), start=2.0, dur=3.0, fx=.4, text=dict(title="Non “correre ogni giorno”", tsize=116, pos="top")),
    dict(clip=clip(7), start=0.0, dur=3.0, vertical=True, text=dict(title="Due uscite a settimana", tsize=124, pos="top")),
    dict(clip=clip(2), start=5.0, dur=3.0, vertical=True, text=dict(title="Per quattro settimane", tsize=124, pos="top")),
    dict(clip=clip(3), start=7.0, dur=3.2, fx=.45, text=dict(title="Poi, se vuoi, ne aggiungi una", tsize=108, pos="top")),
    dict(clip=clip(10), start=13.5, dur=3.0, fx=.2, text=dict(title="La costanza batte l’entusiasmo 💙", tsize=104, pos="top")),
    dict(clip=clip(1), start=18.0, dur=3.6, fx=.62, text=dict(title="Comincia piccolo", cta=True, pos="mid", dim=True, tsize=116)),
], "Il proposito più piccolo è quello che dura 💙🏃\n\n"
   "A gennaio viene voglia di promettersi tutto: correre ogni giorno, la maratona, dieci chili in meno. Poi arriva febbraio.\n\n"
   "Prova così: due uscite a settimana, per quattro settimane. Poi, se ti va, ne aggiungi una. Piccolo, ma fatto davvero.\n\n"
   "Qual è il tuo proposito di corsa per il 2027? Scrivilo nei commenti, così te lo ricordiamo 👇" + CTA + "\n\n" + HT + " #motivazione #propositi2027 #costanza",
    bpm=98, seed=2, mood="calm")

carosello("2027-01-03-settimana", "2027-01-03T13:00", [
    dict(kind="cover", label="Da salvare", title="La settimana in 5 consigli", sub="Il ripasso di tutto quello che abbiamo visto", photo="34"),
    dict(kind="point", n=1, title="Pioggia sì, temporale no", body="Guarda l’allerta, parti controvento e cambiati appena rientri.", photo="51", foot="1/5"),
    dict(kind="point", n=2, title="Sullo sterrato, passi corti", body="Sguardo qualche metro avanti e corri a sensazione, non a ritmo.", photo="35", foot="2/5"),
    dict(kind="point", n=3, title="Piedi in ordine", body="Calze tecniche, un dito di spazio nella scarpa, unghie corte. Le vesciche non si bucano da soli.", photo="25", foot="3/5"),
    dict(kind="point", n=4, title="Riparti dal facile", body="Gennaio senza strafare: niente chilometri doppi per rimediare alle feste.", photo="30", foot="4/5"),
    dict(kind="point", n=5, title="Comincia piccolo", body="Due uscite a settimana per quattro settimane. Poi ne aggiungi una.", photo="46", foot="5/5"),
    dict(kind="cta", title="La prima settimana piena del 2027 inizia domani", body="Corri con un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="37", tsize=88,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un podologo."),
], "La settimana in 5 consigli 📌\n\n"
   "🌧️ Pioggia sì, temporale no: guarda l’allerta\n"
   "🌾 Sterrato: passi corti, corri a sensazione\n"
   "🦶 Piedi: calze tecniche, scarpe con spazio, unghie corte\n"
   "🗓️ Gennaio: riparti dal facile\n"
   "💙 Il proposito più piccolo è quello che dura\n\n"
   "Salvalo per ripassarlo prima della prossima uscita." + "\n\nIndicazioni di orientamento: non sostituiscono il parere di un medico o di un podologo." + CTA + "\n\n" + HT)

# ------------------------------------------------------------------ STORIE
giorni = ["2026-12-28", "2026-12-29", "2026-12-30", "2026-12-31", "2027-01-01", "2027-01-02", "2027-01-03"]

consigli = [  # 07:00
    ("Guarda il meteo la sera prima", "Pioggia, vento, allerta: decidi la sera orario e percorso, e prepara i vestiti giusti.", "58"),
    ("Cambia percorso ogni tanto", "Strade nuove, un tratto di sterrato, un giro al contrario: la testa si stanca prima delle gambe.", "35"),
    ("Unghie corte e dritte", "Tagliale qualche giorno prima del lungo o della gara, non la sera prima.", "08"),
    ("San Silvestro? Parti piano", "Se corri una gara di fine anno, i primi 2 km un filo più lenti del previsto. Poi festeggia.", "42"),
    ("Buon 2027 🎉", "Oggi conta solo muoversi un po’ e stare bene. Il resto riparte domani.", "55"),
    ("Due o tre uscite bastano", "Per cominciare, due o tre corse a settimana fatte bene valgono più di sette fatte di corsa.", "13"),
    ("Prepara la settimana", "Domenica sera guarda l’agenda e segna i giorni di corsa. Quello che è scritto si salta meno.", "48"),
]
fatti = [  # 15:30
    dict(big="5 litri", title="al minuto", body="È il sangue che il cuore di un adulto pompa a riposo. Durante uno sforzo intenso può arrivare a 4–5 volte tanto.", photo="59", bigsize=200),
    dict(big="In volo", title="la differenza con il cammino", body="Camminando c’è sempre almeno un piede a terra. Correndo c’è un istante in cui entrambi i piedi sono sollevati: è la fase di volo.", photo="03", bigsize=190),
    dict(big="Ematoma", title="subungueale", body="È il nome medico dell’unghia nera: un piccolo versamento di sangue sotto l’unghia, spesso per la punta del piede che batte contro la scarpa.", photo="21", bigsize=170),
    dict(big="25 giri", title="di pista", body="Tanti ne servono per i 10.000 metri. Il record del mondo è di Joshua Cheptegei: 26:11.00 a Valencia nel 2020, poco più di un minuto a giro.", photo="26", bigsize=200),
    dict(big="La prima alba", title="Punta Palascìa, Otranto", body="È il punto più a est della penisola italiana. Qui, a pochi chilometri da Tricase, per tradizione si saluta la prima alba dell’anno.", photo="37", bigsize=150),
    dict(big="89 anni", title="Fauja Singh", body="Corse la sua prima maratona a Londra nel 2000, a 89 anni. Nel 2011 concluse quella di Toronto dichiarando di averne 100.", photo="43", bigsize=200),
    dict(big="1968", title="la prima pista sintetica", body="Alle Olimpiadi di Città del Messico l’atletica si corse per la prima volta su una pista in materiale sintetico invece che in terra battuta.", photo="10", bigsize=220),
]
allenamenti = [  # 18:30
    ("Facile 40’ + allunghi", "Se piove forte, va bene anche il tapis roulant:", ["35’ a ritmo da conversazione", "4 allunghi da 20 secondi", "5’ di camminata e mobilità"], "40"),
    ("Fartlek sullo sterrato 40’", "Dopo 10’ facili:", ["6 × (2’ più svelto + 2’ piano)", "conta lo sforzo, non il ritmo", "chiudi con 10’ tranquilli"], "26"),
    ("Forza per i piedi 15’", "3 giri:", ["sollevamenti sui talloni, 15", "equilibrio su una gamba, 30 secondi per lato", "raccogli un asciugamano con le dita, 1’", "camminata sulle punte, 30 metri"], "18"),
    ("San Silvestro", "Corri una gara stasera? Buona corsa! Altrimenti:", ["30–40’ facili al mattino", "3 allunghi sciolti", "poi buon cenone"], "54"),
    ("Riposo, o una camminata", "Primo giorno dell’anno:", ["riposo senza sensi di colpa", "oppure 30–45’ di camminata all’aria aperta", "10’ di mobilità"], "37"),
    ("Progressivo 40’", "Si riparte con calma:", ["20’ a ritmo facile", "15’ un po’ più svelto, ma comodo", "5’ di defaticamento"], "30"),
    ("Il lungo", "Ritmo tranquillo, sempre:", ["1h–1h20’ in base al livello", "colazione leggera 2 ore prima", "acqua se superi l’ora"], "33"),
]
domani = [  # 21:00, anteprima del post del giorno dopo
    ("Fuori dall’asfalto", "Il reel di tecnica: come cambia il passo sullo sterrato.", "35"),
    ("Vesciche e unghie nere", "Ep. 11 degli infortuni del runner: prevenirle e quando farti vedere.", "14"),
    ("Come si comincia", "Dalla richiesta alla prima seduta: il reel di San Silvestro.", "16"),
    ("Ripartire a gennaio", "5 regole per il primo mese dell’anno. Buon anno! 🎉", "56"),
    ("Il proposito più piccolo", "Il reel del sabato: quello che dura davvero.", "41"),
    ("La settimana in 5 consigli", "Il ripasso da salvare.", "34"),
    ("Una nuova settimana", "La prima piena del 2027: un consiglio al mattino, un post alle 13, l’allenamento alle 18:30.", "28"),
]
for g, (t, b, ph), f, (ta, ba, it, pa), (tn, bn, pn) in zip(giorni, consigli, fatti, allenamenti, domani):
    storia(f"{g}-0700-consiglio", f"{g}T07:00", dict(kind="story", label="Consiglio del giorno", title=t, body=b, photo=ph))
    storia(f"{g}-1530-lo-sapevi", f"{g}T15:30", dict(kind="story", label="Lo sapevi?", **f))
    storia(f"{g}-1830-allenamento", f"{g}T18:30", dict(kind="story", label="Allenamento di oggi", title=ta, body=ba, items=it, note="Esempio: adattalo al tuo livello.", photo=pa))
    storia(f"{g}-2100-domani", f"{g}T21:00", dict(kind="story", label="Domani alle 13", title=tn, body=bn, photo=pn))

salva("settimana")
