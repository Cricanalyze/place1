import sys, json, uuid, requests; sys.path.insert(0,'/app/backend/tests')
from conftest import *
email = f"test_pend_{uuid.uuid4().hex[:6]}+clerk_test@example.com"
uid = requests.post(f"{CLERK}/users", json={"email_address":[email],"password":"PlaceMate-Test-2026!","skip_password_checks":True}, headers=CH).json()["id"]
c = Client(uid)
print(c.post("/onboarding", json={"role":"college","college":{"name":"TEST_ Pending College UI","official_email":"test_pcol@example.com","contact_person":"TEST TPO","phone":"9000000006","address":"TEST addr"}}).status_code)
org = c.get("/me").json()["org"]["id"]
json.dump({"uid": uid, "org": org}, open("/app/backend/tests/_tmp/pending.json","w"))
print(uid, org)
