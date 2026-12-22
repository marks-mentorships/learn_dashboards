SELECT
    dashboard_id,
    title,
    CASE
        WHEN views_90d = 0 THEN 'retire'
        WHEN owner IS NULL THEN 'find owner'
        ELSE 'keep'
    END AS action
FROM dashboard_catalog;
