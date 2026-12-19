alter table public.plans add column if not exists visibile_fino date;

drop policy if exists ps_r on public.planned_sessions;
create policy ps_r on public.planned_sessions for select to public
  using (
    is_coach_of(athlete_id)
    or (
      athlete_id = auth.uid()
      and exists (
        select 1 from public.plans p
        where p.id = planned_sessions.plan_id
          and p.status = 'pubblicato'
          and (p.visibile_fino is null or planned_sessions.session_date <= p.visibile_fino)
      )
    )
  );
