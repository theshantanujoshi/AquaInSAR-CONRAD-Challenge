"""Regression check for month-boundary look-ahead in the telemetry QA."""
from pathlib import Path
import unittest
import duckdb


class MonthlyBoundaryTests(unittest.TestCase):
    def test_future_readings_do_not_change_previous_month(self):
        db=duckdb.connect()
        db.execute("""CREATE TABLE approved AS SELECT 'MEERUT' district,
           'UPGW' agency,'well' station, 29.0 lat,77.0 lon""")
        db.execute("""CREATE TABLE telemetry AS SELECT a.*, t AS ts,
          -(5+hour(t)*.01+day(t)*.1+CASE WHEN t=TIMESTAMP '2024-01-31 18:00:00'
          THEN 8 ELSE 0 END) AS value FROM approved a
          CROSS JOIN generate_series(TIMESTAMP '2024-01-01', TIMESTAMP '2024-01-31 18:00:00',
                                     INTERVAL '6 hours') k(t)""")
        sql=Path(__file__).with_name("monthly.sql").read_text(encoding="utf-8-sig")
        before=db.execute(sql).fetchall()
        self.assertEqual(len(before),1)
        db.execute("INSERT INTO telemetry SELECT *,TIMESTAMP '2024-02-01 00:00:00',-8.2 FROM approved")
        self.assertEqual(db.execute(sql).fetchall(),before)
