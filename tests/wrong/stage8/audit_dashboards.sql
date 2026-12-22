SELECT dashboard_id, title,
       CASE WHEN owner IS NULL THEN 'find owner' WHEN views_90d = 0 THEN 'retire' ELSE 'keep' END AS action
FROM dashboard_catalog;
