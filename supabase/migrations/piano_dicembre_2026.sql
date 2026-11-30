-- Piano base 2–27 dicembre 2026: 4 bozze (una per atleta). Eseguire nell'SQL editor di Supabase.
-- Le bozze restano 'in preparazione' finché non le pubblichi dalla scheda di ciascun atleta.

-- Biagio Riso
do $$
declare aid uuid; pid bigint;
begin
  select id into strict aid from profiles where full_name ilike 'Biagio Riso';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 57.5, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 74.0, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collapsso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 80.5, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì sera. Nei primi tre giorni niente intensità. Sabato 3 × 3000 a soglia: se il terzo scivola, chiudi lì. La seduta riuscita è quella fatta con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 88.5, "recovery": false, "summary": "Picco del blocco base. Mercoledì 6 × 1000 per il motore, sabato il medio di 35'' è il lavoro vero della settimana, domenica lungo progressivo. Natale venerdì 25: se serve, sposta il lento a sabato mattina."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a E 4''30". Nessun allungo.', 13.5, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a R 4''50" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a E 4''30" + 6x100 m sciolti in progressione.', 11, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a R 5''00" molto sciolto.', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a E 4''30" ritmo unico. Mai sotto 4''25".', 18, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', 'Mattina 1h bici Z2. Ore 12.30: 55'' a E 4''30".', 12, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc E 4''30" + 6 km a M 3''30" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a R 4''50".', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a E 4''35" + 4x100 m. Nulla di più.', 7, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a R 5''00" + 4x200 m a T 3''20".', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLAPSSO · 21,1 km', '3 km risc + 21,1 km a RG 3''20"-3''25" + 2 km def.
Come si corre: primi 5 km a M 3''25", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a RG 3''22". Ultimi 3 km a RG 3''20" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a R 5''00" molto sciolto. Niente bici, niente pesi.', 8, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a E 4''35". Nessuna qualità.', 14.5, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a R 4''50" + blocco tecnico 10''. Sera: FORZA.', 9.5, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a E 4''30" + 6x100 m.', 11.5, null, null, true, 3),
    (pid, aid, '2026-12-19', 'soglia', 'Soglia 3x3000 m', '20'' risc E 4''30" + 3x3000 a T 3''20" rec 3'' in corsa (600 m a R 5''00") + 10'' def.
Se il terzo ripetuto scivola oltre 3''26", chiudi lì.', 17, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a E 4''30" ritmo unico.', 20, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', 'Mattina 1h bici Z2. Ore 12.30: 1h a E 4''30".', 13.5, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc E 4''30" + 6x1000 a RG10 3''08" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''05": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a R 4''50".', 8.5, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + allunghi', '45'' a E 4''30" + 6x100 m. Se non riesci, sposta a sabato mattina e fai sabato il lento.', 10, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc E 4''30" + 35'' a M 3''28" + 10'' def. Sera: FORZA.
Il medio di 35'' è il lavoro vero della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a E 4''30", ultimi 25'' a E 4''05".', 23.5, null, null, true, 3);
end $$;

-- Rocco Bisanti
do $$
declare aid uuid; pid bigint;
begin
  select id into strict aid from profiles where full_name ilike 'Rocco Bisanti';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 56.8, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 73.5, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collapsso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 79.6, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì sera. Nei primi tre giorni niente intensità. Sabato 3 × 3000 a soglia: se il terzo scivola, chiudi lì. La seduta riuscita è quella fatta con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 87.8, "recovery": false, "summary": "Picco del blocco base. Mercoledì 6 × 1000 per il motore, sabato il medio di 35'' è il lavoro vero della settimana, domenica lungo progressivo. Natale venerdì 25: se serve, sposta il lento a sabato mattina."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a E 4''34". Nessun allungo.', 13.3, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a R 4''55" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a E 4''34" + 6x100 m sciolti in progressione.', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a R 5''05" molto sciolto.', 6.4, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a E 4''34" ritmo unico. Mai sotto 4''28".', 17.8, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a E 4''34".', 11.8, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc E 4''34" + 6 km a M 3''53" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a R 4''55".', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a E 4''39" + 4x100 m. Nulla di più.', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a R 5''05" + 4x200 m a T 3''35".', 6.4, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLAPSSO · 21,1 km', '3 km risc + 21,1 km a RG 3''36"-3''42" + 2 km def.
Come si corre: primi 5 km a M 3''48", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a RG 3''38". Ultimi 3 km a RG 3''36" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a R 5''05" molto sciolto. Niente pesi.', 7.9, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a E 4''39". Nessuna qualità.', 14.3, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a R 4''55" + blocco tecnico 10''. Sera: FORZA.', 9.3, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a E 4''34" + 6x100 m.', 11.4, null, null, true, 3),
    (pid, aid, '2026-12-19', 'soglia', 'Soglia 3x3000 m', '20'' risc E 4''34" + 3x3000 a T 3''35" rec 3'' in corsa (600 m a R 5''05") + 10'' def.
Se il terzo ripetuto scivola oltre 3''41", chiudi lì.', 17, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a E 4''34" ritmo unico.', 19.7, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a E 4''34".', 13.3, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc E 4''34" + 6x1000 a RG10 3''23" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''19": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a R 4''55".', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + allunghi', '45'' a E 4''34" + 6x100 m. Se non riesci, sposta a sabato mattina e fai sabato il lento.', 9.9, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc E 4''34" + 35'' a M 3''51" + 10'' def. Sera: FORZA.
Il medio di 35'' è il lavoro vero della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a E 4''34", ultimi 25'' a E 4''08".', 23.2, null, null, true, 3);
end $$;

-- Gianluca Ciardo
do $$
declare aid uuid; pid bigint;
begin
  select id into strict aid from profiles where full_name ilike 'Gianluca Ciardo';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 46.6, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 67.6, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collapsso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 68.5, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì sera. Nei primi tre giorni niente intensità. Sabato 3 × 3000 a soglia: se il terzo scivola, chiudi lì. La seduta riuscita è quella fatta con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 77.9, "recovery": false, "summary": "Picco del blocco base. Mercoledì 6 × 1000 per il motore, sabato il medio di 35'' è il lavoro vero della settimana, domenica lungo progressivo. Natale venerdì 25: se serve, sposta il lento a sabato mattina."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a E 5''33". Nessun allungo.', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a R 5''56" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a E 5''33" + 6x100 m sciolti in progressione.', 8.9, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a R 6''08" molto sciolto.', 5.3, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a E 5''33" ritmo unico. Mai sotto 5''27".', 14.6, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a E 5''33".', 9.7, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc E 5''33" + 6 km a M 4''47" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a R 5''56".', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a E 5''39" + 4x100 m. Nulla di più.', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a R 6''08" + 4x200 m a T 4''19".', 5.3, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLAPSSO · 21,1 km', '3 km risc + 21,1 km a RG 4''20"-4''27" + 2 km def.
Come si corre: primi 5 km a M 4''40", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a RG 4''23". Ultimi 3 km a RG 4''20" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a R 6''08" molto sciolto. Niente pesi.', 6.5, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a E 5''39". Nessuna qualità.', 11.8, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a R 5''56" + blocco tecnico 10''. Sera: FORZA.', 7.7, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a E 5''33" + 6x100 m.', 9.3, null, null, true, 3),
    (pid, aid, '2026-12-19', 'soglia', 'Soglia 3x3000 m', '20'' risc E 5''33" + 3x3000 a T 4''19" rec 3'' in corsa (600 m a R 6''08") + 10'' def.
Se il terzo ripetuto scivola oltre 4''27", chiudi lì.', 17, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a E 5''33" ritmo unico.', 16.2, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a E 5''33".', 10.9, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc E 5''33" + 6x1000 a RG10 4''03" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 4''02": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a R 5''56".', 6.9, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + allunghi', '45'' a E 5''33" + 6x100 m. Se non riesci, sposta a sabato mattina e fai sabato il lento.', 8.1, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc E 5''33" + 35'' a M 4''44" + 10'' def. Sera: FORZA.
Il medio di 35'' è il lavoro vero della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a E 5''33", ultimi 25'' a E 5''02".', 19.0, null, null, true, 3);
end $$;

-- Salvatore Marini
do $$
declare aid uuid; pid bigint;
begin
  select id into strict aid from profiles where full_name ilike 'Salvatore Marini';
  update planned_sessions set is_current = false where athlete_id = aid and session_date >= '2026-11-30';
  insert into plans (athlete_id, title, start_date, end_date, generated, status, params)
  values (aid, 'Blocco base · 2–27 dicembre 2026', '2026-12-02', '2026-12-27', false, 'bozza', '{"weeks": [{"n": 1, "mon": "2026-11-30", "phase": "base", "km": 49.7, "recovery": false, "summary": "Rientro dopo Fermo: zero qualità. Corsa facile, tecnica e allunghi per tenere sveglie le gambe. Il lavoro vero riparte la settimana prossima: adesso si recupera."}, {"n": 2, "mon": "2026-12-07", "phase": "build", "km": 69.5, "recovery": false, "summary": "Settimana centrale: medio mercoledì, sblocco venerdì e domenica 13 il Collapsso, un lungo veloce controllato. Primi 5 km con calma, poi il passo che sai tenere. L''obiettivo non è il tempo: è arrivare al km 18 con energia da spendere."}, {"n": 3, "mon": "2026-12-14", "phase": "build", "km": 72.1, "recovery": false, "summary": "Settimana post-gara: qualità spostata a sabato, forza giovedì sera. Nei primi tre giorni niente intensità. Sabato 3 × 3000 a soglia: se il terzo scivola, chiudi lì. La seduta riuscita è quella fatta con la testa."}, {"n": 4, "mon": "2026-12-21", "phase": "build", "km": 80.9, "recovery": false, "summary": "Picco del blocco base. Mercoledì 6 × 1000 per il motore, sabato il medio di 35'' è il lavoro vero della settimana, domenica lungo progressivo. Natale venerdì 25: se serve, sposta il lento a sabato mattina."}]}'::jsonb)
  returning id into pid;
  insert into planned_sessions (plan_id, athlete_id, session_date, type, title, description, target_km, target_min, structure, is_current, priority) values
    (pid, aid, '2026-12-02', 'lento', 'Lento', '1h a E 5''14". Nessun allungo.', 11.6, null, null, true, 3),
    (pid, aid, '2026-12-03', 'recupero', 'Recupero + tecnica', '40'' a R 5''29" + blocco tecnico 10'' (skip basso, skip alto, calciata, 2x30 m ciascuno).', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-04', 'lento', 'Lento + allunghi', '50'' a E 5''14" + 6x100 m sciolti in progressione.', 9.4, null, null, true, 3),
    (pid, aid, '2026-12-05', 'recupero', 'Recupero', '30'' a R 5''40" molto sciolto.', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-06', 'lungo', 'Lungo', '1h20'' a E 5''14" ritmo unico. Mai sotto 5''09".', 15.5, null, null, true, 3),
    (pid, aid, '2026-12-07', 'lento', 'Lento', '55'' a E 5''14".', 10.3, null, null, true, 3),
    (pid, aid, '2026-12-08', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-09', 'medio', 'Medio breve', '20'' risc E 5''14" + 6 km a M 4''24" + 10'' def.', 14, null, null, true, 3),
    (pid, aid, '2026-12-10', 'recupero', 'Recupero', '40'' a R 5''29".', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-11', 'recupero', 'Sblocco', '30'' a E 5''20" + 4x100 m. Nulla di più.', 6.0, null, null, true, 3),
    (pid, aid, '2026-12-12', 'recupero', 'Pre-gara', '25'' molto lento a R 5''40" + 4x200 m a T 3''54".', 5.7, null, null, true, 3),
    (pid, aid, '2026-12-13', 'ritmo_gara', 'COLLAPSSO · 21,1 km', '3 km risc + 21,1 km a RG 3''55"-4''01" + 2 km def.
Come si corre: primi 5 km a M 4''18", non più veloce, qualunque cosa faccia il gruppo. Km 6–18 a RG 3''57". Ultimi 3 km a RG 3''55" se le gambe rispondono, altrimenti mantieni.
L''obiettivo non è il tempo: è arrivare al km 18 potendo accelerare. Gel al km 7 e al km 14, gli stessi che useremo a Ostia.', 26, null, null, true, 3),
    (pid, aid, '2026-12-14', 'recupero', 'Recupero', '40'' a R 5''40" molto sciolto. Niente pesi.', 7.1, null, null, true, 3),
    (pid, aid, '2026-12-15', 'riposo', 'Riposo corsa', 'Solo upper + core 20''. Ancora niente gambe.', 0, null, null, true, 3),
    (pid, aid, '2026-12-16', 'lento', 'Lento', '1h05'' a E 5''20". Nessuna qualità.', 12.5, null, null, true, 3),
    (pid, aid, '2026-12-17', 'recupero', 'Recupero + tecnica', '45'' a R 5''29" + blocco tecnico 10''. Sera: FORZA.', 8.4, null, null, true, 3),
    (pid, aid, '2026-12-18', 'lento', 'Lento + allunghi', '50'' a E 5''14" + 6x100 m.', 9.9, null, null, true, 3),
    (pid, aid, '2026-12-19', 'soglia', 'Soglia 3x3000 m', '20'' risc E 5''14" + 3x3000 a T 3''54" rec 3'' in corsa (600 m a R 5''40") + 10'' def.
Se il terzo ripetuto scivola oltre 4''01", chiudi lì.', 17, null, null, true, 3),
    (pid, aid, '2026-12-20', 'lungo', 'Lungo', '1h30'' a E 5''14" ritmo unico.', 17.2, null, null, true, 3),
    (pid, aid, '2026-12-21', 'lento', 'Lento', '1h a E 5''14".', 11.6, null, null, true, 3),
    (pid, aid, '2026-12-22', 'riposo', 'Riposo corsa + forza', 'FORZA.', 0, null, null, true, 3),
    (pid, aid, '2026-12-23', 'vo2max', 'VO2max / RG10', '20'' risc E 5''14" + 6x1000 a RG10 3''41" rec 2'' in corsa (400 m) + 10'' def.
Limite assoluto 3''38": sotto quel passo non stai facendo un richiamo, stai facendo una gara.', 17, null, null, true, 3),
    (pid, aid, '2026-12-24', 'recupero', 'Recupero', '40'' a R 5''29".', 7.5, null, null, true, 3),
    (pid, aid, '2026-12-25', 'lento', 'Lento + allunghi', '45'' a E 5''14" + 6x100 m. Se non riesci, sposta a sabato mattina e fai sabato il lento.', 8.6, null, null, true, 3),
    (pid, aid, '2026-12-26', 'medio', 'Medio', '20'' risc E 5''14" + 35'' a M 4''22" + 10'' def. Sera: FORZA.
Il medio di 35'' è il lavoro vero della settimana: devi finirlo potendo continuare.', 16, null, null, true, 3),
    (pid, aid, '2026-12-27', 'lungo_progressivo', 'Lungo progressivo', '1h45'': primi 1h20'' a E 5''14", ultimi 25'' a E 4''45".', 20.2, null, null, true, 3);
end $$;
