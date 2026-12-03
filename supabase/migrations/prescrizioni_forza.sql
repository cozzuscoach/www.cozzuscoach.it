-- Prescrizione del potenziamento scritta dal coach sul singolo giorno. Eseguire nell'SQL editor di Supabase. Idempotente.
alter table planned_sessions add column if not exists forza_prescrizione jsonb;
