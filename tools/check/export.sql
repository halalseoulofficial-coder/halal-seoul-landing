-- Source query for tools/check/products.json.
-- Top 100 barcodes by distinct scanning users in the last 60 days, with the
-- verdict the app shows today: new_barcode first, else the current halal_labels row.
-- Barcodes and ingredient lists are deliberately not selected.
with top as (
  select barcode_value bv, count(distinct user_id) u
  from scan_sessions
  where barcode_value is not null
    and created_at > now() - interval '60 days'
    and overall_status is not null
  group by 1
),
cur as (
  select t.u,
    coalesce(n.status::text, l.status::text) status,
    coalesce(n.certified_by, l.certified_by) is not null certified,
    coalesce(n.product_name_eng, m.product_name_eng) name_en,
    coalesce(n.product_name, m.product_name) name_ko,
    m.product_type,
    replace(coalesce(n.reason_eng, l.reason), E'\n', ' ') reason
  from top t
  left join new_barcode n on n.barcode_value = t.bv
  left join barcodes b on b.barcode_value = t.bv
  left join halal_labels l on l.barcode_id = b.id and l.is_current
  left join lateral (
    select product_name, product_name_eng, product_type
    from admin_barcode_product_metadata where barcode_id = b.id limit 1
  ) m on true
),
ranked as (
  select row_number() over (order by u desc, name_ko) rank, *
  from cur
  where status in ('halal', 'halal_ingredients', 'mashbooh', 'haram')
    and name_en is not null and name_ko is not null and reason <> ''
  order by u desc, name_ko
  limit 100
)
select jsonb_build_object(
  'checked', to_char(now() at time zone 'Asia/Seoul', 'YYYY-MM-DD'),
  'source', 'Most-scanned barcodes in the Halal Seoul app, last 60 days; verdict = the current label in the app database',
  'products', jsonb_agg(jsonb_build_object(
    'rank', rank, 'status', status, 'certified', certified, 'name_en', name_en,
    'name_ko', name_ko, 'product_type', product_type, 'reason', reason) order by rank)
) from ranked;
