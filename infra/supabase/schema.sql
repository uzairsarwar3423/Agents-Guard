-- Enable UUID extension
create extension if not exists "uuid-ossp";

-- EVENTS TABLE
create table events (
  id uuid primary key default uuid_generate_v4(),
  agent_id text not null,
  session_id text,
  event_type text not null,
  content jsonb,
  metadata jsonb default '{}'::jsonb,
  risk_score float default 0.0,
  created_at timestamp with time zone default timezone('utc'::text, now()) not null
);

-- FLAGS TABLE
create table flags (
  id uuid primary key default uuid_generate_v4(),
  event_id uuid references events(id),
  rule_id text,
  severity text check (severity in ('low', 'medium', 'high', 'critical')),
  description text,
  resolved boolean default false,
  created_at timestamp with time zone default timezone('utc'::text, now())
);

-- RLS POLICIES
alter table events enable row level security;
alter table flags enable row level security;

create policy "Public read access" on events for select using (true);
