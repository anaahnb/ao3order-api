create table public.works (
  id                uuid primary key default gen_random_uuid(),
  user_id           uuid not null references auth.users(id) on delete cascade,
  title             text not null,
  author            text,
  ao3_url           text not null,
  ao3_work_id       bigint not null,
  last_chapter_read int  not null default 0 check (last_chapter_read >= 0),
  total_chapters    int  check (total_chapters is null or total_chapters >= 1),
  summary           text,
  status            text not null default 'reading'
                    check (status in ('reading','plan_to_read','finished','dropped')),
  created_at        timestamptz not null default now(),
  updated_at        timestamptz not null default now(),
  unique (user_id, ao3_work_id)
);

create index works_user_id_idx on public.works (user_id);

alter table public.works enable row level security;

create policy "works: owners has total acess"
  on public.works for all to authenticated
  using (auth.uid() = user_id)
  with check (auth.uid() = user_id);
