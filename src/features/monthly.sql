-- Grain: one reliable month per source-local UPGW station key.
WITH eligible AS (
    SELECT g.district,g.agency,g.station,g.lat,g.lon,g.ts,min(-g.value) AS depth
    FROM telemetry g JOIN approved USING (district,agency,station,lat,lon)
    WHERE g.ts IS NOT NULL AND minute(g.ts)=0 AND second(g.ts)=0 AND hour(g.ts)%6=0
    GROUP BY g.district,g.agency,g.station,g.lat,g.lon,g.ts
    HAVING count(DISTINCT g.value)=1
      AND bool_and(coalesce(isfinite(g.value) AND g.value BETWEEN -200 AND 0,false))
), neighbors AS (
    SELECT *,lag(depth) OVER w AS preceding, lead(depth) OVER w AS following,
      lag(ts) OVER w AS last_reading,lead(ts) OVER w AS next_reading
    FROM eligible WINDOW w AS (PARTITION BY district,agency,station,lat,lon,date_trunc('month',ts) ORDER BY ts)
), flags AS (
    SELECT *, CASE WHEN ts-last_reading=INTERVAL '6 hours' AND next_reading-ts=INTERVAL '6 hours'
          AND abs(depth-preceding)>5 AND abs(depth-following)>5 AND abs(preceding-following)<1
          THEN 1 ELSE 0 END AS spike,
        sum(CASE WHEN ts-last_reading=INTERVAL '6 hours' AND depth=preceding THEN 0 ELSE 1 END)
          OVER (PARTITION BY district,agency,station,lat,lon,date_trunc('month',ts) ORDER BY ts) AS run
    FROM neighbors
), runs AS (
    SELECT *, count(*) OVER (PARTITION BY district,agency,station,lat,lon,date_trunc('month',ts),run) AS run_length
    FROM flags
), observed AS (
    SELECT district,agency,station,lat,lon,CAST(ts AS DATE) AS obs_date,
       median(depth) FILTER (WHERE spike=0 AND run_length<29) AS depth,
       count(*) FILTER (WHERE spike=0 AND run_length<29) AS readings,
       sum(spike) AS spikes, count(*) FILTER (WHERE run_length>=29) AS flat_readings
    FROM runs GROUP BY district,agency,station,lat,lon,CAST(ts AS DATE)
)
SELECT district,agency,station,lat,lon,date_trunc('month',obs_date)::DATE AS period,
       median(depth) FILTER (WHERE readings>=2) AS depth_m,
       count(*) FILTER (WHERE readings>=2) AS valid_days,
       sum(spikes) AS spike_count,sum(flat_readings) AS flat_count
FROM observed GROUP BY district,agency,station,lat,lon,date_trunc('month',obs_date)::DATE
HAVING count(*) FILTER (WHERE readings>=2)>=ceil(.75*day(last_day(period)))
