SELECT
    decision,
    COUNT(*) AS total,
    AVG(confidence) AS avg_conf
FROM ai_decisions
GROUP BY decision;
