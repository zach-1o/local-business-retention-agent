from datetime import date
from main import Client, segment, draft, run, integration_health
T=date(2026,12,14); checks=[]
def ck(name,cond): checks.append((name,bool(cond)))
ck("win_back",segment(Client("A",date(2026,9,1),5),T)=="win_back")
ck("lapsed_new",segment(Client("A",date(2026,9,1),1),T)=="lapsed_new")
ck("review_recovery_priority",segment(Client("A",date(2026,9,1),5,rating=1,review_replied=False),T)=="review_recovery")
ck("active",segment(Client("A",date(2026,12,10),5,rating=5),T)=="active")
ck("replied_negative_not_recovery",segment(Client("A",date(2026,12,10),5,rating=1,review_replied=True),T)=="active")
ck("draft_no_invented_offer","%" not in draft(Client("Asha",date(2026,9,1),5),"win_back") and "Asha" in draft(Client("Asha",date(2026,9,1),5),"win_back"))
ck("all_gated",all(r["send_gate"]=="human_review" for r in run([Client("A",date(2026,9,1),5)],T)))
ck("health_missing",integration_health([{"name":"A"}])!=[])
ck("health_bad_rating","row0:rating_out_of_range" in integration_health([{"name":"A","last_visit":"2026-01-01","visits":1,"rating":9}]))
ck("health_clean",integration_health([{"name":"A","last_visit":"2026-01-01","visits":1,"rating":5}])==[])
# held-out
ck("held_boundary_45",segment(Client("A",date(2026,10,30),3),T)=="win_back")
ck("held_boundary_44",segment(Client("A",date(2026,10,31),3),T)=="active")
p=sum(v for _,v in checks); print(f"{p}/{len(checks)} checks pass")
for n,v in checks:
    if not v: print("FAIL",n)
raise SystemExit(0 if p==len(checks) else 1)
