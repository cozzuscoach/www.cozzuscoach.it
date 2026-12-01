-- Potenziamento nel programma: il coach indica il distretto del giorno (upper, leg, core, total). Eseguire nell'SQL editor di Supabase. Idempotente.
alter table planned_sessions add column if not exists forza_distretto text;
