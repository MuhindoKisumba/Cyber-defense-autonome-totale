/* =====================================================
    CYBER DEFENSE AUTONOME - COEUR SQL
===================================================== */

-- Politique de sécurité
CREATE TABLE IF NOT EXISTS security_policy (
    id SERIAL PRIMARY KEY,
    min_score_block INT DEFAULT 80,
    min_score_disable INT DEFAULT 120,
    require_human_validation BOOLEAN DEFAULT TRUE
);

INSERT INTO security_policy DEFAULT VALUES
ON CONFLICT DO NOTHING;

-- Décisions IA
CREATE TABLE IF NOT EXISTS ai_decisions (
    id SERIAL PRIMARY KEY,
    ip TEXT,
    username TEXT,
    ueba_score INT,
    attack_score INT,
    decision TEXT, -- BLOCK / ALERT / IGNORE / DISABLE
    confidence FLOAT,
    status TEXT DEFAULT 'PENDING',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Feedback humain (apprentissage)
CREATE TABLE IF NOT EXISTS ai_feedback (
    id SERIAL PRIMARY KEY,
    decision_id INT,
    is_correct BOOLEAN,
    reviewed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Actions exécutées
CREATE TABLE IF NOT EXISTS autonomous_actions (
    id SERIAL PRIMARY KEY,
    decision_id INT,
    action TEXT,
    status TEXT,
    executed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Vue globale décision
CREATE OR REPLACE VIEW v_ai_context AS
SELECT
    s.ip,
    s.username,
    s.risk_score,
    COALESCE(a.attack_score,0) AS attack_score
FROM security_risk_log s
LEFT JOIN v_attack_score a ON s.ip = a.ip;
