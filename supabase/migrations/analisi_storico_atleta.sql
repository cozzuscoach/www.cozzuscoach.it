create table if not exists public.analisi_atleta (
  id bigint generated always as identity primary key,
  athlete_id uuid not null references public.profiles(id) on delete cascade,
  coach_id uuid not null references public.profiles(id),
  created_at timestamptz not null default now(),
  ultima_seduta date,
  riepilogo jsonb not null,
  risultato jsonb not null
);
alter table public.analisi_atleta enable row level security;
create policy "aa_leggi_coach" on public.analisi_atleta for select using (is_coach_of(athlete_id));
create index if not exists analisi_atleta_idx on public.analisi_atleta (athlete_id, created_at desc);
