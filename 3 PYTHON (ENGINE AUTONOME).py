import psycopg2, os, requests

conn = psycopg2.connect("dbname=gestion_ecole user=postgres password=mot_de_passe")
cur = conn.cursor()

def block_ip(ip):
    os.system(f"iptables -A INPUT -s {ip} -j DROP")

def disable_user(user):
    os.system(f"passwd -l {user}")

def alert(msg):
    requests.post("https://api.telegram.org/botTOKEN/sendMessage",
                  data={"chat_id":"123456","text":msg})

cur.execute("SELECT ip, username, risk_score, attack_score FROM v_ai_context")

for ip, user, risk, attack in cur.fetchall():

    decision, conf = decide(risk, attack)

    cur.execute("""
        INSERT INTO ai_decisions(ip, username, ueba_score, attack_score, decision, confidence)
        VALUES (%s,%s,%s,%s,%s,%s)
        RETURNING id
    """, (ip, user, risk, attack, decision, conf))

    decision_id = cur.fetchone()[0]

    # Lire politique
    cur.execute("SELECT min_score_block, min_score_disable FROM security_policy LIMIT 1")
    policy = cur.fetchone()

    if decision == "BLOCK" and risk >= policy[0]:
        block_ip(ip)

    elif decision == "DISABLE" and risk >= policy[1]:
        disable_user(user)

    elif decision == "ALERT":
        alert(f" Suspicious: {user} {ip}")

    cur.execute("""
        INSERT INTO autonomous_actions(decision_id, action, status)
        VALUES (%s,%s,'DONE')
    """, (decision_id, decision))

conn.commit()
