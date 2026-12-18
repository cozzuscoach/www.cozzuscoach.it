-- Preparazione mentale: risposte specifiche per la gara
-- Eseguire dopo prep_seduta_v2.sql. Idempotente.

insert into prep_replies (fear, session_kind, feel, body) values
-- ritmo
('ritmo','gara','teso','Il ritmo di gara non si subisce, si sceglie. Parti sul passo che hai preparato, lascia che la tensione scenda nei primi minuti e prenditi quello che è tuo.'),
('ritmo','gara','stanco','In gara la stanchezza arriva sempre, ed è il momento in cui si vede chi si è preparato davvero. Tieni il ritmo scelto e difendi ogni passo.'),
('ritmo','gara','carico','Questo è il giorno per cui hai lavorato. Tieni il ritmo con autorità e non lasciare che sia la gara a decidere per te.'),
-- partenza
('partenza','gara','teso','Il primo chilometro è la trappola della gara: troppo veloce e la paghi dopo. Parti sul passo scelto e lascia andare chi parte forte.'),
('partenza','gara','stanco','Parti più piano di quanto ti sembri giusto. Le gambe si sveglieranno e la gara si decide nella seconda metà.'),
('partenza','gara','carico','Hai energia da vendere: trattienila nei primi minuti. Chi ha pazienza all’inizio è quello che supera gli altri alla fine.'),
-- finire
('finire','gara','teso','Non devi arrivare perfetto, devi arrivare. Dividi la gara in pezzi e pensa solo al prossimo: il traguardo arriva da solo.'),
('finire','gara','stanco','Quando la gara si fa dura il corpo chiede di rallentare, ed è lì che si vince. Tieni il passo, un pezzo alla volta.'),
('finire','gara','carico','Sei pronto a chiudere forte: tieni la testa sul prossimo tratto e fa’ che il finale sia il tuo momento.'),
-- gambe
('gambe','gara','teso','Le gambe pesanti in gara sono normali e passano. Accorcia la falcata, respira e riprendi con la stessa convinzione.'),
('gambe','gara','stanco','Gambe piene in gara non è un problema: è il momento di affidarsi alla tecnica e alla testa. Il passo torna.'),
('gambe','gara','carico','Se le gambe si appesantiscono, non è la fine: alza il ritmo del respiro e torna dentro la gara.'),
-- fatica
('fatica','gara','teso','La fatica nei primi chilometri è normale e non dice nulla sul risultato. Respira, cerca il passo e vai avanti.'),
('fatica','gara','stanco','Fatica precoce in gara: non giudicarla, è solo il corpo che si scalda. Cerca un’andatura che puoi tenere fino al traguardo.'),
('fatica','gara','carico','Se senti fatica presto, la gara è appena iniziata. Concentrati sul respiro e lascia che la fatica sia parte del lavoro.'),
-- nervi
('nervi','gara','teso','Il nervosismo prima della gara è energia: usala. Oggi non devi dimostrare niente a nessuno, solo fare la tua gara.'),
('nervi','gara','stanco','Teso e stanco prima di partire: va bene così. Parti con calma, la tensione scende da sola al primo chilometro.'),
('nervi','gara','carico','La carica di oggi è un vantaggio. Usala per restare concentrato sul tuo passo, non per correre più forte di quanto hai pianificato.')
on conflict (fear, session_kind, feel) do update set body = excluded.body;
