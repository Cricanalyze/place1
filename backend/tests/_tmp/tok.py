import sys, requests; sys.path.insert(0,'/app/backend/tests')
from conftest import *
out = open("/app/backend/tests/_tmp/toks.txt","w")
for role in ["company","college","admin","student"]:
    r = requests.post(f"{CLERK}/sign_in_tokens", json={"user_id": clerk_uid(USERS[role]), "expires_in_seconds": 3600}, headers=CH).json()
    out.write(f"{role} {r['token']}\n")
import json, os
p = "/app/backend/tests/_tmp/pending.json"
if os.path.exists(p):
    uid = json.load(open(p))["uid"]
    out.write("pending " + requests.post(f"{CLERK}/sign_in_tokens", json={"user_id": uid}, headers=CH).json()["token"] + "\n")
print("ok")
