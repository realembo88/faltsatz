-- Faltsatz: Tabellen für den Online-Raum (Testbetrieb)
-- Im Supabase-Dashboard unter "SQL Editor" einfügen und auf "Run" klicken.

create table if not exists public.rooms (
  code text primary key,
  data jsonb not null,
  updated_at timestamptz not null default now()
);

create table if not exists public.players (
  room text not null,
  id text not null,
  data jsonb not null,
  primary key (room, id)
);

create table if not exists public.turns (
  room text not null,
  id text not null,
  data jsonb not null,
  primary key (room, id)
);

-- Zugriff für die Webseite (Publishable Key = Rolle anon) freigeben
grant usage on schema public to anon;
grant select, insert, update, delete on public.rooms, public.players, public.turns to anon;

-- Zugriff: Im Test darf jeder mit dem Publishable Key lesen und schreiben.
-- Für die echte App werden diese Regeln später verschärft.
alter table public.rooms enable row level security;
alter table public.players enable row level security;
alter table public.turns enable row level security;

drop policy if exists "Test: alles erlaubt" on public.rooms;
drop policy if exists "Test: alles erlaubt" on public.players;
drop policy if exists "Test: alles erlaubt" on public.turns;
create policy "Test: alles erlaubt" on public.rooms for all to anon using (true) with check (true);
create policy "Test: alles erlaubt" on public.players for all to anon using (true) with check (true);
create policy "Test: alles erlaubt" on public.turns for all to anon using (true) with check (true);

-- Live-Updates für alle drei Tabellen einschalten
alter publication supabase_realtime add table public.rooms, public.players, public.turns;
