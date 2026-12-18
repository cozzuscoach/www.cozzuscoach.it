create table if not exists public.workout_likes (
  workout_id bigint primary key references public.workouts(id) on delete cascade,
  coach_id uuid not null references public.profiles(id),
  created_at timestamptz not null default now()
);

alter table public.workout_likes enable row level security;

create policy wl_lettura on public.workout_likes for select to public
  using (exists (select 1 from public.workouts w where w.id = workout_id and (w.athlete_id = auth.uid() or is_coach_of(w.athlete_id))));

create policy wl_inserisci on public.workout_likes for insert to public
  with check (coach_id = auth.uid() and exists (select 1 from public.workouts w where w.id = workout_id and is_coach_of(w.athlete_id)));

create policy wl_rimuovi on public.workout_likes for delete to public
  using (coach_id = auth.uid());
