-- Grain: one climate record per district and month. Complete calendar windows only.
WITH imd AS (
 SELECT upper(district) AS district,make_date(year,month::INTEGER,1) AS period,
 CASE WHEN valid_days=day(last_day(make_date(year,month::INTEGER,1))) AND rainfall_mm>=0 THEN rainfall_mm END AS rain
 FROM read_csv_auto($imd) WHERE upper(district) IN (SELECT DISTINCT district FROM stations)
), power AS (
 SELECT upper(district) AS district,make_date(year,month::INTEGER,1) AS period,
 CASE WHEN EVPTRNS_mm_day>=0 THEN EVPTRNS_mm_day*day(last_day(make_date(year,month::INTEGER,1))) END AS et,
 CASE WHEN GWETROOT_frac BETWEEN 0 AND 1 THEN GWETROOT_frac END AS soil,
 CASE WHEN T2M_C BETWEEN -30 AND 65 THEN T2M_C END AS temperature
 FROM read_csv_auto($power) WHERE upper(district) IN (SELECT DISTINCT district FROM stations)
), joined AS (
 SELECT imd.district,imd.period,imd.rain,power.et,power.soil,power.temperature,imd.rain-power.et AS balance
 FROM imd LEFT JOIN power USING(district,period)
)
SELECT district,period,rain AS rain_1m,et AS transpiration_1m,soil AS soil_1m,temperature AS temp_1m,balance AS p_minus_transpiration_1m,
 CASE WHEN count(rain) OVER w3=3 THEN sum(rain) OVER w3 END rain_3m,
 CASE WHEN count(rain) OVER w6=6 THEN sum(rain) OVER w6 END rain_6m,
 CASE WHEN count(rain) OVER w12=12 THEN sum(rain) OVER w12 END rain_12m,
 CASE WHEN count(balance) OVER w3=3 THEN sum(balance) OVER w3 END p_minus_transpiration_3m,
 CASE WHEN count(balance) OVER w6=6 THEN sum(balance) OVER w6 END p_minus_transpiration_6m,
 CASE WHEN count(balance) OVER w12=12 THEN sum(balance) OVER w12 END p_minus_transpiration_12m
FROM joined
WINDOW w3 AS (PARTITION BY district ORDER BY period RANGE BETWEEN INTERVAL '2 months' PRECEDING AND CURRENT ROW),
w6 AS (PARTITION BY district ORDER BY period RANGE BETWEEN INTERVAL '5 months' PRECEDING AND CURRENT ROW),
w12 AS (PARTITION BY district ORDER BY period RANGE BETWEEN INTERVAL '11 months' PRECEDING AND CURRENT ROW)
