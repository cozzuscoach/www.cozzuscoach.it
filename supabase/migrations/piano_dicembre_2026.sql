-- Piano base 2–27 dicembre 2026: 4 bozze (una per atleta). Eseguire nell'SQL editor di Supabase.
-- Le bozze restano 'in preparazione' finché non le pubblichi dalla scheda di ciascun atleta.

-- Biagio Riso
do $$
declare aid uuid; pid bigint;
begin
  aid := 'dcf53d3a-db45-4ddf-9722-f6fbbf4e3b8d'::uuid;
  delete from planned_sessions where plan_id in (select id from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%');
  delete from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 57.5, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 74.0, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collepasso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 75.5, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì e venerdì sera. Nei primi tre giorni niente intensità. Sabato sei salite da tre minuti: si costruisce la forza che ti serve, con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 88.5, "recovery": false, "summary": "Picco del blocco base. Martedì forza, mercoledì 6 × 1000 per il motore. Venerdì la prima seduta di hill sprint: aspettati indolenzimento ai polpacci, è normale. Sabato il medio di 10 km è il lavoro della settimana, domenica lungo progressivo. Natale venerdì 25: la seduta resta la stessa."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a 4''30". Nessun allungo.', 13.5, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a 4''50" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a 4''30" + 6x100 m sciolti in progressione.', 11, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a 5''00" molto sciolto.', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a 4''30" ritmo unico. Mai sotto 4''25".', 18, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', 'Mattina 1h bici Z2. Ore 12.30: 55'' a 4''30".', 12, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc 4''30" + 6 km a 3''30" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a 4''50".', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a 4''35" + 4x100 m. Nulla di più.', 7, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a 5''00" + 4x200 m a 3''20".', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLEPASSO · 21,1 km', '3 km risc + 21,1 km a 3''20"-3''25" + 2 km def.
Come si corre: primi 5 km a 3''25", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a 3''22". Ultimi 3 km a 3''20" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a 5''00" molto sciolto. Niente bici, niente pesi.', 8, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a 4''35". Nessuna qualità.', 14.5, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a 4''50" + blocco tecnico 10''. Sera: FORZA.', 9.5, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a 4''30" + 6x100 m. Sera: FORZA.', 11.5, null, null, true, 3),
    (pid, aid, '2026-12-19', 'altro', 'Ripetuti in salita lunghe', '20'' di riscaldamento facile in piano.
6x3'' in salita al 6–8%, RPE 8/10. Recupero in discesa a passo lento (circa 2 minuti e mezzo).
10'' di defaticamento.
In salita il passo lo decide lo sforzo, non il cronometro.', 12, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a 4''30" ritmo unico.', 20, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', 'Mattina 1h bici Z2. Ore 12.30: 1h a 4''30".', 13.5, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc 4''30" + 6x1000 a 3''08" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''05": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a 4''50".', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + hill sprint', '45'' a 4''30".
In coda: 6x60 metri in salita all''8%. Recupero completo (2 minuti e mezzo - 3 minuti), scendendo camminando. Partenza da fermo, busto avanti, spinta completa.
Sera: FORZA.
Aspettati indolenzimento ai polpacci: è normale.', 10, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc 4''30" + 10 km a 3''28" + 10'' def.
Il medio di 10km è il lavoro della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a 4''30", ultimi 25'' a 4''05".', 23.5, null, null, true, 3);
end $$;

-- Rocco Bisanti
do $$
declare aid uuid; pid bigint;
begin
  aid := '58105d90-e4e0-4582-87f6-05085099db5e'::uuid;
  delete from planned_sessions where plan_id in (select id from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%');
  delete from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 56.8, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 73.5, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collepasso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 74.6, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì e venerdì sera. Nei primi tre giorni niente intensità. Sabato sei salite da tre minuti: si costruisce la forza che ti serve, con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 87.8, "recovery": false, "summary": "Picco del blocco base. Martedì forza, mercoledì 6 × 1000 per il motore. Venerdì la prima seduta di hill sprint: aspettati indolenzimento ai polpacci, è normale. Sabato il medio di 10 km è il lavoro della settimana, domenica lungo progressivo. Natale venerdì 25: la seduta resta la stessa."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a 4''34". Nessun allungo.', 13.3, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a 4''55" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a 4''34" + 6x100 m sciolti in progressione.', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a 5''05" molto sciolto.', 6.4, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a 4''34" ritmo unico. Mai sotto 4''28".', 17.8, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a 4''34".', 11.8, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc 4''34" + 6 km a 3''53" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a 4''55".', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a 4''39" + 4x100 m. Nulla di più.', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a 5''05" + 4x200 m a 3''35".', 6.4, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLEPASSO · 21,1 km', '3 km risc + 21,1 km a 3''36"-3''42" + 2 km def.
Come si corre: primi 5 km a 3''48", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a 3''38". Ultimi 3 km a 3''36" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a 5''05" molto sciolto. Niente pesi.', 7.9, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a 4''39". Nessuna qualità.', 14.3, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a 4''55" + blocco tecnico 10''. Sera: FORZA.', 9.3, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a 4''34" + 6x100 m. Sera: FORZA.', 11.4, null, null, true, 3),
    (pid, aid, '2026-12-19', 'altro', 'Ripetuti in salita lunghe', '20'' di riscaldamento facile in piano.
6x3'' in salita al 6–8%, RPE 8/10. Recupero in discesa a passo lento (circa 2 minuti e mezzo).
10'' di defaticamento.
In salita il passo lo decide lo sforzo, non il cronometro.', 12, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a 4''34" ritmo unico.', 19.7, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a 4''34".', 13.3, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc 4''34" + 6x1000 a 3''23" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''19": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a 4''55".', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + hill sprint', '45'' a 4''34".
In coda: 6x60 metri in salita all''8%. Recupero completo (2 minuti e mezzo - 3 minuti), scendendo camminando. Partenza da fermo, busto avanti, spinta completa.
Sera: FORZA.
Aspettati indolenzimento ai polpacci: è normale.', 9.9, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc 4''34" + 10 km a 3''51" + 10'' def.
Il medio di 10km è il lavoro della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a 4''34", ultimi 25'' a 4''08".', 23.2, null, null, true, 3);
end $$;

-- Gianluca Ciardo
do $$
declare aid uuid; pid bigint;
begin
  aid := '76d93af5-4e00-485d-8f7d-8b1adc0ab1be'::uuid;
  delete from planned_sessions where plan_id in (select id from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%');
  delete from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 46.6, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 67.6, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collepasso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 63.5, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì e venerdì sera. Nei primi tre giorni niente intensità. Sabato sei salite da tre minuti: si costruisce la forza che ti serve, con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 77.9, "recovery": false, "summary": "Picco del blocco base. Martedì forza, mercoledì 6 × 1000 per il motore. Venerdì la prima seduta di hill sprint: aspettati indolenzimento ai polpacci, è normale. Sabato il medio di 10 km è il lavoro della settimana, domenica lungo progressivo. Natale venerdì 25: la seduta resta la stessa."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a 5''33". Nessun allungo.', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a 5''56" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a 5''33" + 6x100 m sciolti in progressione.', 8.9, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a 6''08" molto sciolto.', 5.3, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a 5''33" ritmo unico. Mai sotto 5''27".', 14.6, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a 5''33".', 9.7, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc 5''33" + 6 km a 4''47" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a 5''56".', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a 5''39" + 4x100 m. Nulla di più.', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a 6''08" + 4x200 m a 4''19".', 5.3, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLEPASSO · 21,1 km', '3 km risc + 21,1 km a 4''20"-4''27" + 2 km def.
Come si corre: primi 5 km a 4''40", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a 4''23". Ultimi 3 km a 4''20" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a 6''08" molto sciolto. Niente pesi.', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a 5''39". Nessuna qualità.', 11.8, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a 5''56" + blocco tecnico 10''. Sera: FORZA.', 7.7, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a 5''33" + 6x100 m. Sera: FORZA.', 9.3, null, null, true, 3),
    (pid, aid, '2026-12-19', 'altro', 'Ripetuti in salita lunghe', '20'' di riscaldamento facile in piano.
6x3'' in salita al 6–8%, RPE 8/10. Recupero in discesa a passo lento (circa 2 minuti e mezzo).
10'' di defaticamento.
In salita il passo lo decide lo sforzo, non il cronometro.', 12, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a 5''33" ritmo unico.', 16.2, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a 5''33".', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc 5''33" + 6x1000 a 4''03" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 4''02": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a 5''56".', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + hill sprint', '45'' a 5''33".
In coda: 6x60 metri in salita all''8%. Recupero completo (2 minuti e mezzo - 3 minuti), scendendo camminando. Partenza da fermo, busto avanti, spinta completa.
Sera: FORZA.
Aspettati indolenzimento ai polpacci: è normale.', 8.1, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc 5''33" + 10 km a 4''44" + 10'' def.
Il medio di 10km è il lavoro della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a 5''33", ultimi 25'' a 5''02".', 19.0, null, null, true, 3);
end $$;

-- Salvatore Marini
do $$
declare aid uuid; pid bigint;
begin
  aid := '2d6bd53c-e6a3-4414-b2c6-85a26f425c55'::uuid;
  delete from planned_sessions where plan_id in (select id from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%');
  delete from plans where athlete_id = aid and status = 'bozza' and title like 'Blocco base%';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 49.7, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 69.5, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collepasso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 67.1, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì e venerdì sera. Nei primi tre giorni niente intensità. Sabato sei salite da tre minuti: si costruisce la forza che ti serve, con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 80.9, "recovery": false, "summary": "Picco del blocco base. Martedì forza, mercoledì 6 × 1000 per il motore. Venerdì la prima seduta di hill sprint: aspettati indolenzimento ai polpacci, è normale. Sabato il medio di 10 km è il lavoro della settimana, domenica lungo progressivo. Natale venerdì 25: la seduta resta la stessa."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a 5''14". Nessun allungo.', 11.6, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a 5''29" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a 5''14" + 6x100 m sciolti in progressione.', 9.4, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a 5''40" molto sciolto.', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a 5''14" ritmo unico. Mai sotto 5''09".', 15.5, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a 5''14".', 10.3, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc 5''14" + 6 km a 4''24" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a 5''29".', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a 5''20" + 4x100 m. Nulla di più.', 6.0, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a 5''40" + 4x200 m a 3''54".', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLEPASSO · 21,1 km', '3 km risc + 21,1 km a 3''55"-4''01" + 2 km def.
Come si corre: primi 5 km a 4''18", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a 3''57". Ultimi 3 km a 3''55" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a 5''40" molto sciolto. Niente pesi.', 7.1, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a 5''20". Nessuna qualità.', 12.5, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a 5''29" + blocco tecnico 10''. Sera: FORZA.', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a 5''14" + 6x100 m. Sera: FORZA.', 9.9, null, null, true, 3),
    (pid, aid, '2026-12-19', 'altro', 'Ripetuti in salita lunghe', '20'' di riscaldamento facile in piano.
6x3'' in salita al 6–8%, RPE 8/10. Recupero in discesa a passo lento (circa 2 minuti e mezzo).
10'' di defaticamento.
In salita il passo lo decide lo sforzo, non il cronometro.', 12, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a 5''14" ritmo unico.', 17.2, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a 5''14".', 11.6, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc 5''14" + 6x1000 a 3''41" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''38": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a 5''29".', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + hill sprint', '45'' a 5''14".
In coda: 6x60 metri in salita all''8%. Recupero completo (2 minuti e mezzo - 3 minuti), scendendo camminando. Partenza da fermo, busto avanti, spinta completa.
Sera: FORZA.
Aspettati indolenzimento ai polpacci: è normale.', 8.6, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc 5''14" + 10 km a 4''22" + 10'' def.
Il medio di 10km è il lavoro della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a 5''14", ultimi 25'' a 4''45".', 20.2, null, null, true, 3);
end $$;
