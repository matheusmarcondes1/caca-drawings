-- Aplicado no projeto Supabase provisório. Avisos do Ateliê da Cacá. Schema próprio, não exposto na API; o Worker só fala com public.caca_api.
create schema if not exists caca;
revoke all on schema caca from public, anon, authenticated;
create table caca.chave (id int primary key default 1 check (id = 1), hash text not null);
create table caca.inscricoes (
  endpoint text primary key, p256dh text not null, auth text not null,
  hora smallint not null check (hora between 0 and 23), dias smallint[] not null, fuso text not null,
  estado jsonb not null default '{}', ultimo_envio date, ignorados int not null default 0,
  ultimo_teste timestamptz, criado timestamptz not null default now());
alter table caca.chave enable row level security;
alter table caca.inscricoes enable row level security;
create function public.caca_api(segredo text, acao text, dados jsonb default '{}') returns jsonb
language plpgsql security definer set search_path = '' as $$
declare r jsonb; f text;
begin
  if not exists (select 1 from caca.chave c where c.hash = encode(sha256(convert_to(coalesce(segredo, ''), 'UTF8')), 'hex')) then raise exception 'negado' using errcode = '42501'; end if;
  if acao = 'assinar' then
    if (select count(*) from caca.inscricoes) >= 50 and not exists (select 1 from caca.inscricoes i where i.endpoint = dados->>'endpoint') then raise exception 'cheio'; end if;
    select name into f from pg_catalog.pg_timezone_names where name = dados->>'fuso';
    insert into caca.inscricoes as i (endpoint, p256dh, auth, hora, dias, fuso, estado)
    values (dados->>'endpoint', dados->>'p256dh', dados->>'auth', (dados->>'hora')::smallint, array(select jsonb_array_elements_text(dados->'dias')::smallint), coalesce(f, 'America/Sao_Paulo'), coalesce(dados->'estado', '{}'))
    on conflict (endpoint) do update set p256dh = excluded.p256dh, auth = excluded.auth, hora = excluded.hora, dias = excluded.dias, fuso = excluded.fuso, estado = excluded.estado, ignorados = 0;
    return '{"ok":true}';
  elsif acao = 'estado' then
    update caca.inscricoes i set estado = dados->'estado', ignorados = 0 where i.endpoint = dados->>'endpoint'; return jsonb_build_object('ok', found);
  elsif acao = 'sair' then
    delete from caca.inscricoes i where i.endpoint = dados->>'endpoint'; return '{"ok":true}';
  elsif acao = 'teste' then
    update caca.inscricoes i set ultimo_teste = now() where i.endpoint = dados->>'endpoint' and (i.ultimo_teste is null or i.ultimo_teste < now() - interval '10 seconds')
    returning jsonb_build_object('endpoint', i.endpoint, 'p256dh', i.p256dh, 'auth', i.auth) into r; return r;
  elsif acao = 'devidos' then
    -- Não avisa quem já desenhou no dia. Depois de 6 avisos sem abrir o app, passa a um por semana.
    with d as (update caca.inscricoes i set ultimo_envio = (now() at time zone i.fuso)::date, ignorados = i.ignorados + 1
      where extract(hour from now() at time zone i.fuso) = i.hora and extract(dow from now() at time zone i.fuso)::smallint = any (i.dias)
        and i.ultimo_envio is distinct from (now() at time zone i.fuso)::date and coalesce(i.estado->>'ultima', '') <> to_char(now() at time zone i.fuso, 'YYYY-MM-DD')
        and (i.ignorados < 6 or i.ultimo_envio <= (now() at time zone i.fuso)::date - 7)
      returning i.endpoint, i.p256dh, i.auth, i.estado)
    select coalesce(jsonb_agg(to_jsonb(d)), '[]') into r from d; return r;
  end if;
  raise exception 'ação desconhecida';
end $$;
revoke all on function public.caca_api(text, text, jsonb) from public, authenticated;
grant execute on function public.caca_api(text, text, jsonb) to anon;
-- insert into caca.chave (hash) values ('<sha256 do SEGREDO do Worker>');
