-- Grain: one station and forecast-origin month. The lead column is only a label.
WITH dates AS (
  SELECT min(period) first_month,max(period) last_month FROM monthly
), spine AS (
  SELECT s.station_key,s.district,x.period::DATE AS period
  FROM stations s CROSS JOIN dates
  CROSS JOIN LATERAL generate_series(first_month,last_month,INTERVAL '1 month') x(period)
), history AS (
 SELECT s.station_key,s.district,s.period,m.depth_m,m.valid_days,m.spike_count,m.flat_count,
   lag(m.depth_m,1) OVER w AS prev_depth,lag(m.depth_m,3) OVER w AS depth_3m,
   lag(m.depth_m,6) OVER w AS depth_6m,lag(m.depth_m,12) OVER w AS depth_year,
   lag(m.depth_m,11) OVER w-lag(m.depth_m,12) OVER w AS seasonal_naive,
   regr_slope(m.depth_m,year(s.period)*12+month(s.period)) OVER historical_window AS trend_m_month,
   count(m.depth_m) OVER historical_window AS trend_months,
   lead(m.depth_m) OVER w-m.depth_m drawdown_m
 FROM spine s LEFT JOIN monthly m USING(station_key,period)
 WINDOW w AS (PARTITION BY s.station_key ORDER BY s.period),
 historical_window AS (PARTITION BY s.station_key ORDER BY s.period ROWS BETWEEN 35 PRECEDING AND CURRENT ROW)
), annual AS (
 SELECT station_key,year(period) AS season_year,
 max(depth_m) FILTER (WHERE month(period)=5) AS may_depth,
 max(depth_m) FILTER (WHERE month(period)=8) AS aug_depth,
 max(depth_m) FILTER (WHERE month(period)=11) AS nov_depth
 FROM monthly GROUP BY station_key,year(period)
)
SELECT h.station_key,h.district,h.period,(h.period+INTERVAL '1 month')::DATE AS label_month,
       h.depth_m,h.valid_days,h.spike_count,h.flat_count,h.depth_m-h.prev_depth AS delta_1m,
       h.depth_m-h.depth_3m AS delta_3m,h.depth_m-h.depth_6m AS delta_6m,
       h.depth_m-h.depth_year AS delta_12m,h.seasonal_naive,
       CASE WHEN h.trend_months>=18 THEN h.trend_m_month END AS trend_m_month,
       a.nov_depth-a.may_depth AS pre_post_drawdown,
       CASE WHEN a.may_depth-a.aug_depth>.25 THEN (a.may_depth-a.nov_depth)/(a.may_depth-a.aug_depth) END AS recharge_recovery,
       sin(2*pi()*month(h.period)/12) AS season_sin,cos(2*pi()*month(h.period)/12) AS season_cos,
       h.drawdown_m
FROM history h LEFT JOIN annual a ON h.station_key=a.station_key
AND a.season_year=year(h.period)-CASE WHEN month(h.period)<12 THEN 1 ELSE 0 END
WHERE h.depth_m IS NOT NULL AND h.drawdown_m IS NOT NULL
