"""Settimana 14 - 20 dicembre 2026 (7 post + 28 storie)."""
from comune import *

# ------------------------------------------------------------------ POST DELLE 13:00
carosello("2026-12-14-colazione", "2026-12-14T13:00", [
    dict(kind="cover", label="Alimentazione", title="Corri al mattino? Cosa mangiare prima e dopo", sub="5 regole semplici per chi esce presto", photo="56", tsize=106),
    dict(kind="point", n=1, title="Uscita facile? Basta poco", body="Per 30–45 minuti tranquilli molti runner stanno bene con poco: un bicchiere d’acqua, magari un caffè. Conta come ti senti tu.", photo="13", foot="1/5"),
    dict(kind="point", n=2, title="Lungo o ripetute? Qualcosa prima", body="Per i lavori intensi o le uscite oltre l’ora, uno spuntino leggero 30–60 minuti prima: pane e miele, una banana, due fette biscottate.", photo="33", foot="2/5"),
    dict(kind="point", n=3, title="Prova in allenamento, non in gara", body="Anche lo stomaco si allena. Quello che funziona prima dei lunghi è quello che mangerai la mattina della gara.", photo="53", foot="3/5"),
    dict(kind="point", n=4, title="Dopo: la colazione vera", body="Al rientro carboidrati e un po’ di proteine: latte o yogurt, pane o cereali, frutta. Niente di complicato.", photo="07", foot="4/5"),
    dict(kind="point", n=5, title="Ascolta lo stomaco", body="Nausea, crampi, cali di energia? Annota cosa hai mangiato e quando: dopo qualche uscita capisci cosa funziona per te.", photo="46", foot="5/5"),
    dict(kind="cta", title="La colazione giusta è quella che funziona per te", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Con il diario dei pasti.", photo="24", tsize=92,
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un nutrizionista."),
], "Corri al mattino? Cosa mangiare prima e dopo 🍞🏃\n\n"
   "1️⃣ Uscita facile: spesso basta un bicchiere d’acqua, magari un caffè\n"
   "2️⃣ Lungo o ripetute: uno spuntino leggero 30–60 minuti prima\n"
   "3️⃣ Prova in allenamento quello che mangerai prima della gara\n"
   "4️⃣ Al rientro la colazione vera: carboidrati e un po’ di proteine\n"
   "5️⃣ Annota cosa mangi e come ti senti: impari cosa funziona per te\n\n"
   "Tu prima di correre mangi qualcosa o esci a stomaco vuoto? Scrivilo nei commenti 👇"
   "\n\nIndicazioni di orientamento: non sostituiscono il parere di un medico o di un nutrizionista." + CTA + "\n\n" + HT + " #alimentazione #colazione #corsamattutina")

video("2026-12-15-andature", "2026-12-15T13:00", [
    dict(clip=clip(3), start=0.5, dur=3.0, fx=.42, text=dict(label="Tecnica", title="3 esercizi per un passo migliore", tsize=104, pos="top")),
    dict(clip=clip(2), start=1.0, dur=3.4, vertical=True, text=dict(title="Skip basso", sub="Passi piccoli e rapidissimi, sull’avampiede.", tsize=112, pos="top")),
    dict(clip=clip(10), start=5.0, dur=3.4, fx=.5, text=dict(title="Calciata dietro", sub="Il tallone sale verso il gluteo, busto alto.", tsize=112, pos="top")),
    dict(clip=clip(7), start=3.5, dur=3.4, vertical=True, text=dict(title="Skip alto", sub="Ginocchio su, braccia attive, senza piegarti indietro.", tsize=112, pos="top")),
    dict(clip=clip(1), start=9.0, dur=3.2, fx=.45, text=dict(title="Dopo il riscaldamento: 2 × 30 m ciascuno", tsize=96, pos="top")),
    dict(clip=clip(0), start=2.0, dur=3.6, fx=.4, text=dict(title="Corri meglio, non solo di più", cta=True, pos="mid", dim=True, tsize=104)),
], "3 esercizi per un passo migliore 👣⚡\n\n"
   "Le andature sono esercizi di tecnica che si fanno dopo il riscaldamento, prima delle ripetute o una volta a settimana dopo una corsa facile.\n\n"
   "🔹 skip basso: passi piccoli e rapidissimi, sull’avampiede\n"
   "🔹 calciata dietro: il tallone sale verso il gluteo, busto alto\n"
   "🔹 skip alto: ginocchio su, braccia attive, busto dritto\n\n"
   "2 × 30 metri ciascuno, tornando indietro camminando. Conta la qualità, non la velocità." + CTA + "\n\n" + HT + " #tecnicadicorsa #andature #skip")

carosello("2026-12-16-schiena", "2026-12-16T13:00", [
    dict(kind="cover", label="Infortuni del runner · Ep. 9", title="Il mal di schiena del runner", sub="Quando la zona lombare si fa sentire", photo="30", tsize=124),
    dict(kind="point", title="Come si presenta", body="Rigidità o dolore nella parte bassa della schiena, durante o dopo la corsa. Spesso peggiora negli ultimi chilometri, quando la postura cede.", photo="45"),
    dict(kind="point", title="Perché succede", body="Di solito più cose insieme: core e glutei poco allenati, tante ore seduti, chilometri aumentati troppo in fretta, molte discese.", photo="40"),
    dict(kind="point", title="Cosa fare", body="Per qualche giorno riduci ritmo e chilometri, scegli terreni regolari e resta in movimento: camminate e mobilità leggera, entro il fastidio.", photo="13"),
    dict(kind="point", title="Come prevenirlo", body="Due sedute di forza a settimana per core e glutei, pause dalla sedia durante il giorno, aumenti di volume graduali.", photo="18"),
    dict(kind="point", title="Quando farti vedere", body="Se il dolore scende lungo la gamba, con formicolii o perdita di forza, se ti sveglia di notte, se è comparso dopo una caduta o non migliora in un paio di settimane.", photo="29", bsize=38),
    dict(kind="cta", title="Schiena forte, corsa più leggera", body="Un programma costruito sui tuoi dati, rivisto e seguito dal coach. Con la forza dentro.", photo="35", tsize=100,
         note="Indicazioni di orientamento: non sostituiscono il parere di un professionista."),
], "Infortuni del runner · Ep. 9 — Il mal di schiena del runner 🏃‍♂️\n\n"
   "Ore in macchina o alla scrivania, poi la corsa la sera: la zona lombare se ne accorge. Nelle slide:\n"
   "📍 come si presenta\n❓ perché succede\n✅ cosa fare\n🛡️ come prevenirlo\n🚩 quando farti vedere\n\n"
   "Salvalo e giralo a chi corre dopo una giornata seduto." + ORIENT + CTA + "\n\n" + HT + " #infortuni #maldischiena #lombalgia #prevenzione")

video("2026-12-17-notifica", "2026-12-17T13:00", [
    dict(clip=clip(1), start=3.0, dur=3.0, fx=.45, text=dict(label="Come funziona", title="Ore 7: cosa ti aspetta oggi?", tsize=104, pos="top")),
    dict(clip=clip(7), start=5.5, dur=3.4, vertical=True, text=dict(title="Ogni mattina una notifica", sub="Con la seduta del giorno.", tsize=104, pos="top")),
    dict(clip=clip(3), start=8.0, dur=3.2, fx=.45, text=dict(title="E il perché di quella seduta", sub="Ritmi e zone calcolati sui tuoi dati.", tsize=104, pos="top")),
    dict(clip=clip(2), start=7.0, dur=3.4, vertical=True, text=dict(title="Hai dormito male?", sub="Il coach può adattare la seduta.", tsize=108, pos="top")),
    dict(clip=clip(10), start=7.0, dur=3.4, fx=.5, text=dict(title="Niente dubbi su cosa fare", sub="Esci e corri.", tsize=104, pos="top")),
    dict(clip=clip(0), start=9.0, dur=3.6, fx=.4, text=dict(title="Ogni seduta ha un perché", cta=True, pos="mid", dim=True, tsize=108)),
], "Ore 7: cosa ti aspetta oggi? 📲🏃\n\n"
   "Con Cozzu’s Coach ogni mattina alle 7 arriva una notifica con la seduta del giorno e il perché di quella seduta: "
   "ritmi e zone di frequenza cardiaca sono calcolati sui tuoi dati.\n\n"
   "Se il check-in del mattino dice che hai dormito poco o che sei stanco, il coach può adattare la seduta.\n\n"
   "Tu devi solo uscire e correre." + CTA + "\n\n" + HT + " #pianodiallenamento #coachdicorsa #allenamentopersonalizzato")

carosello("2026-12-18-gare", "2026-12-18T13:00", [
    dict(kind="cover", label="Gare del weekend", title="Domenica 20 dicembre", sub="In Puglia si corre a Foggia: Grandapulia 71100 Run", photo="44", tsize=120),
    dict(kind="point", title="In Puglia", body="Grandapulia 71100 Run\nFoggia · 10 km\nL’ultima occasione dell’anno per una 10 km in regione.", photo="52"),
    dict(kind="point", title="Al Sud", body="Half Marathon Arancia di Ribera DOP\nRibera (AG) · 21,1 km", photo="41"),
    dict(kind="point", title="In Italia", body="Maratona di Pisa · 42,2 km\nLa Pisanina · Pisa · 21,1 km\nMaratonina della Città Murata · Cittadella (PD) · 21,1 km\nCorrida del Progresso · Castel Maggiore (BO) · 21,1 km", photo="57", bsize=38),
    dict(kind="cta", title="Buona gara a chi corre domenica", body="Dopo Natale: Forio in Corsa il 27 dicembre (10 km), We Run Rome e BOclassic a Bolzano il 31. Il calendario completo è su cozzuscoach.it/calendario", photo="54", tsize=98),
], "Gare del weekend: domenica 20 dicembre 🏁\n\n"
   "📍 Grandapulia 71100 Run · Foggia · 10 km\n"
   "📍 Half Marathon Arancia di Ribera DOP · Ribera (AG) · 21,1 km\n"
   "📍 Maratona di Pisa e La Pisanina · Pisa · 42,2 e 21,1 km\n"
   "📍 Maratonina della Città Murata · Cittadella (PD) · 21,1 km\n"
   "📍 Corrida del Progresso · Castel Maggiore (BO) · 21,1 km\n\n"
   "Dopo Natale: Forio in Corsa (NA) il 27 dicembre, We Run Rome e BOclassic a Bolzano il 31.\n\n"
   "Controlla sempre orari e iscrizioni sui siti degli organizzatori. Calendario completo su cozzuscoach.it/calendario\n\n"
   "Chi corre a Foggia? Scrivilo nei commenti e tagga chi viene con te 👇" + CTA + "\n\n" + HT + " #foggia #grandapulia #gare #10km")

video("2026-12-19-unora", "2026-12-19T13:00", [
    dict(clip=clip(0), start=15.0, dur=3.2, fx=.4, text=dict(title="Dicembre corre veloce", tsize=116, pos="top")),
    dict(clip=clip(7), start=0.0, dur=3.0, vertical=True, text=dict(title="Regali, cene, lavoro, famiglia", tsize=108, pos="top")),
    dict(clip=clip(3), start=11.5, dur=3.2, fx=.45, text=dict(title="In mezzo a tutto, un’ora è tua", tsize=108, pos="top")),
    dict(clip=clip(2), start=4.0, dur=3.0, vertical=True, text=dict(title="Non per dimostrare niente", tsize=112, pos="top")),
    dict(clip=clip(10), start=12.0, dur=3.2, fx=.5, text=dict(title="Per respirare e tornare più leggero 💙", tsize=100, pos="top")),
    dict(clip=clip(1), start=17.0, dur=3.6, fx=.45, text=dict(title="Tieniti un’ora", cta=True, pos="mid", dim=True, tsize=116)),
], "Un’ora per te 💙🏃\n\n"
   "A dicembre il tempo sembra non bastare mai: regali, cene, lavoro, famiglia. Proprio per questo vale la pena tenersi un’ora.\n\n"
   "Non per inseguire un tempo o dimostrare qualcosa, ma per uscire, respirare e tornare a casa più leggero. "
   "Anche una corsa breve conta.\n\n"
   "E domani buona gara a chi corre a Foggia, Ribera, Pisa, Cittadella e Castel Maggiore 💪" + CTA + "\n\n" + HT + " #motivazione #natale #corsa",
    bpm=96, seed=19, mood="up")

carosello("2026-12-20-settimana", "2026-12-20T13:00", [
    dict(kind="cover", label="Da salvare", title="La settimana in 5 consigli", sub="Il ripasso di tutto quello che abbiamo visto", photo="32"),
    dict(kind="point", n=1, title="Al mattino: poco se è facile", body="Per i lavori lunghi o intensi uno spuntino leggero prima, e al rientro la colazione vera.", photo="56", foot="1/5"),
    dict(kind="point", n=2, title="Andature dopo il riscaldamento", body="Skip basso, calciata, skip alto: 2 × 30 m ciascuno, curando la qualità.", photo="26", foot="2/5"),
    dict(kind="point", n=3, title="Schiena: forza e pause", body="Core e glutei due volte a settimana e meno ore di fila sulla sedia. Se il dolore scende nella gamba, fatti vedere.", photo="45", foot="3/5"),
    dict(kind="point", n=4, title="Ogni seduta ha un perché", body="Sapere a cosa serve l’allenamento di oggi aiuta a farlo al ritmo giusto.", photo="16", foot="4/5"),
    dict(kind="point", n=5, title="Tieniti un’ora", body="Anche nelle settimane più piene di feste, una corsa breve conta.", photo="58", foot="5/5"),
    dict(kind="cta", title="Una nuova settimana inizia domani", body="Corri con un programma costruito sui tuoi dati, rivisto e seguito dal coach.", photo="36",
         note="Indicazioni di orientamento: non sostituiscono il parere di un medico o di un fisioterapista."),
], "La settimana in 5 consigli 📌\n\n"
   "🍞 Al mattino: poco se l’uscita è facile, uno spuntino prima dei lavori lunghi\n"
   "👣 Andature: skip e calciata dopo il riscaldamento\n"
   "🏃‍♂️ Schiena: forza per core e glutei, pause dalla sedia\n"
   "📲 Ogni seduta ha un perché\n"
   "💙 Tieniti un’ora, anche sotto le feste\n\n"
   "Hai corso a Foggia o altrove? Raccontaci com’è andata nei commenti 👇" + ORIENT + CTA + "\n\n" + HT)

# ------------------------------------------------------------------ STORIE
giorni = ["2026-12-14", "2026-12-15", "2026-12-16", "2026-12-17", "2026-12-18", "2026-12-19", "2026-12-20"]

consigli = [  # 07:00
    ("Prima del caffè, un bicchiere d’acqua", "Dopo la notte ne hai bisogno, soprattutto se stai per uscire a correre.", "37"),
    ("Andature prima delle ripetute", "Skip, calciata e un paio di allunghi dopo il riscaldamento preparano il passo al lavoro veloce.", "03"),
    ("Alzati dalla sedia", "Tante ore seduti irrigidiscono anche e schiena. Ogni ora alzati e cammina un paio di minuti.", "19"),
    ("Trenta secondi di check-in", "Sonno, sensazioni, frequenza a riposo: annotarli al mattino aiuta a capire come affrontare la seduta.", "59"),
    ("Regali per chi corre?", "Calze tecniche, una luce frontale, uno scaldacollo: piccole cose che un runner usa davvero.", "51"),
    ("Corri con chi non corre", "Una camminata veloce in famiglia, o qualcuno in bici accanto a te: anche così si sta insieme.", "40"),
    ("Cambia percorso", "Stesso giro da settimane? Prova una strada nuova: spesso la testa si stanca prima delle gambe.", "35"),
]
fatti = [  # 15:30 (venerdì: gare del weekend)
    dict(big="≈ 100 g", title="di glicogeno nel fegato", body="È la riserva di zuccheri che il fegato tiene a disposizione. Durante la notte in parte si consuma: per questo prima di un lungo al mattino uno spuntino aiuta.", photo="28", bigsize=200),
    dict(big="2004", title="Stefano Baldini", body="Ad Atene vince la maratona olimpica sul percorso storico, da Maratona allo stadio Panathinaiko. È l’oro olimpico più recente dell’Italia in maratona.", photo="42", bigsize=210),
    dict(big="5", title="vertebre lombari", body="Formano la parte bassa della colonna e sostengono buona parte del peso del busto. I muscoli del core e i glutei le aiutano a ogni passo.", photo="60", bigsize=260),
    dict(big="9 ori", title="Paavo Nurmi", body="Il finlandese vince 9 ori olimpici tra il 1920 e il 1928, e spesso corre con un cronometro in mano per controllare il ritmo.", photo="10", bigsize=210),
    None,
    dict(big="1897", title="Maratona di Boston", body="La prima edizione si corre il 19 aprile 1897, con 15 partenti. È la maratona annuale più antica del mondo.", photo="43", bigsize=210),
    dict(big="1925", title="La prima San Silvestro", body="La corsa di fine anno nasce a San Paolo del Brasile, la notte del 31 dicembre 1925. Oggi le San Silvestro si corrono in tutto il mondo.", photo="52", bigsize=210),
]
gare = dict(kind="story", label="Gare del weekend", title="Domenica 20 dicembre", body="In Puglia si corre a Foggia, e non solo:", tsize=104, photo="44",
            items=["Grandapulia 71100 Run · Foggia · 10 km", "Arancia di Ribera DOP · Ribera (AG) · 21,1 km",
                   "Maratona di Pisa e La Pisanina · 42,2 e 21,1 km", "Città Murata · Cittadella (PD) · 21,1 km"],
            note="Dopo Natale: Forio in Corsa il 27, We Run Rome e BOclassic il 31.\nCalendario completo su cozzuscoach.it/calendario")
allenamenti = [  # 18:30
    ("Corsa facile 40’", "Lunedì tranquillo:", ["ritmo da conversazione", "5 minuti di mobilità alla fine", "uno spuntino al rientro"], "13"),
    ("Andature 15’", "Dopo 10’ di corsa facile:", ["skip basso, 2 × 30 m", "calciata dietro, 2 × 30 m", "skip alto, 2 × 20 m", "3 allunghi da 80 m"], "26"),
    ("Core per la schiena 15’", "3 giri:", ["plank, 30 secondi", "plank laterale, 20 secondi per lato", "ponte per i glutei, 12 volte", "bird dog, 10 per lato"], "38"),
    ("Progressivo 45’", "Il ritmo sale piano:", ["15’ facili", "15’ a ritmo medio", "10’ sostenuto ma controllato", "5’ di defaticamento"], "46"),
    ("Fartlek 8 × 1’", "Dopo 15’ di riscaldamento:", ["8 × 1’ un po’ più veloce", "1’ facile tra uno e l’altro", "10’ di defaticamento"], "41"),
    ("Facile o riposo", "Sabato di feste:", ["30–40’ facili, anche in compagnia", "oppure riposo, se la settimana è stata piena", "10’ di mobilità"], "33"),
    ("Il lungo della domenica", "Senza fretta:", ["1h–1h30’ a ritmo facile", "acqua se superi l’ora", "poi vestiti asciutti e colazione vera"], "34"),
]
domani = [  # 21:00, anteprima del post del giorno dopo
    ("3 esercizi per un passo migliore", "Il reel di tecnica: skip e calciata.", "26"),
    ("Il mal di schiena del runner", "Ep. 9 degli infortuni del runner: cosa fare e quando farti vedere.", "45"),
    ("Ore 7: cosa ti aspetta oggi?", "Come funziona la notifica del mattino.", "16"),
    ("Gare del weekend", "Domenica in Puglia si corre la Grandapulia 71100 Run a Foggia.", "54"),
    ("Un’ora per te", "Il reel del sabato, per le settimane piene di feste.", "58"),
    ("La settimana in 5 consigli", "Il ripasso da salvare.", "32"),
    ("Settimana di Natale", "Un consiglio al mattino, un post alle 13, l’allenamento alle 18:30. Anche sotto le feste.", "61"),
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
