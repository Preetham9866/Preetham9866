-- Sunday snapshots cover disjoint Monday through Sunday periods.
WITH weeks AS (
  SELECT Day, Admissions7d AS admissions,
         LAG(Admissions7d) OVER (ORDER BY Day) AS previous
  FROM census WHERE strftime('%w', Day) = '0'
), flags AS (
  SELECT *, 100.0 * (admissions - previous) / previous AS growth
  FROM weeks WHERE previous > 0
)
SELECT Day, admissions, previous, ROUND(growth, 2) AS growth_pct,
       CASE WHEN growth >= 20 THEN 'Review' ELSE 'Monitor' END AS action
FROM flags ORDER BY Day;
