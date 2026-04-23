# Amélioration continue

cur.execute("""
SELECT d.id, d.ueba_score, d.attack_score, f.is_correct
FROM ai_decisions d
JOIN ai_feedback f ON d.id = f.decision_id
""")

data = cur.fetchall()

# Réentraîner modèle avec feedback réel
