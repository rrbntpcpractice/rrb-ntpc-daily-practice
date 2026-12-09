create extension if not exists pgcrypto;
create table if not exists public.questions (
 id uuid primary key default gen_random_uuid(), subject text not null,
 question_hi text not null, question_en text not null,
 options_hi jsonb not null, options_en jsonb not null,
 answer_index integer not null check(answer_index between 0 and 3),
 explanation_hi text default '', explanation_en text default '',
 source text default 'Practice', exam_date date null, created_at timestamptz default now()
);
create table if not exists public.attempts (
 id uuid primary key default gen_random_uuid(), total integer not null,
 correct integer not null, wrong integer not null, skipped integer not null,
 score numeric not null, created_at timestamptz default now()
);
create table if not exists public.rrb_updates (
 id uuid primary key default gen_random_uuid(), title text not null,
 details text default '', source_url text default '', published_on date default current_date,
 created_at timestamptz default now()
);
-- Service role key stays on the server only. Never put it in browser code.
