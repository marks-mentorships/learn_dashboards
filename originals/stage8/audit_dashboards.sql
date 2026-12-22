-- The company has ten dashboards. The table dashboard_catalog lists them:
--   dashboard_id, title, owner (NULL when nobody owns it), views_90d (views in the last 90 days)
--
-- Return one row for each dashboard with the columns dashboard_id, title and action:
--   retire       nobody opened it in the last 90 days, with or without an owner
--   find owner   people use it, but it has no owner
--   keep         everything else
--
-- Run it:  python run_sql.py exercises/stage8/audit_dashboards.sql
-- Check it: save, then press v in the course tab.

SELECT
    dashboard_id,
    title,
    CASE
        WHEN owner = NULL THEN 'find owner'  -- TODO: two problems are hiding here
        ELSE 'keep'
    END AS action
FROM dashboard_catalog;
