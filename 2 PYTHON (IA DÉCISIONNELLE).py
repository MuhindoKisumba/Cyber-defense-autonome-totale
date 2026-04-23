import psycopg2
import pandas as pd
from sklearn.ensemble import RandomForestClassifier

conn = psycopg2.connect("dbname=gestion_ecole user=postgres password=mot_de_passe")

# Charger données
df = pd.read_sql("SELECT risk_score, attack_score FROM v_ai_context", conn)

# Labels simulés (à remplacer par vrai feedback)
df['label'] = df.apply(lambda x: 1 if x['attack_score'] > 80 else 0, axis=1)

X = df[['risk_score','attack_score']]
y = df['label']

model = RandomForestClassifier()
model.fit(X, y)

def decide(risk, attack):
    proba = model.predict_proba([[risk, attack]])[0][1]

    if proba > 0.8:
        return "BLOCK", proba
    elif proba > 0.6:
        return "ALERT", proba
    else:
        return "IGNORE", proba
