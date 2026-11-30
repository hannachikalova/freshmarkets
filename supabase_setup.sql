-- Paste this into Supabase: SQL Editor -> New query -> Run.
-- It makes the table where My recipes are saved.
create table if not exists recipes (
  name text primary key,
  data jsonb not null
);
-- Let the website read and write the table with the public (anon) key.
alter table recipes enable row level security;
create policy "anyone can use recipes" on recipes for all using (true) with check (true);
