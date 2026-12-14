"""Local Business Retention Agent.

Customer-integration + retention workflow for appointment-based local
businesses (salons/spas/wellness): validate booking/review exports from
customer tools, flag lapsed clients and unrecovered negative reviews,
draft grounded win-back messages, and gate every send behind human review.
Deterministic core; an LLM can be plugged in at draft() but no claim is
made that one is called.
"""
from dataclasses import dataclass, field
from datetime import date

@dataclass
class Client:
    name: str; last_visit: date; visits: int; phone: str = ""
    rating: float | None = None; review_replied: bool = True

def integration_health(rows):
    """Check a customer export before trusting it. Returns issues list."""
    issues=[]
    for i,r in enumerate(rows):
        for k in ("name","last_visit","visits"):
            if r.get(k) in (None,""): issues.append(f"row{i}:missing:{k}")
        if r.get("visits") is not None and r["visits"]<0: issues.append(f"row{i}:negative_visits")
        if r.get("rating") is not None and not 1<=r["rating"]<=5: issues.append(f"row{i}:rating_out_of_range")
    return issues

def segment(c: Client, today: date, lapse_days=45):
    days=(today-c.last_visit).days
    if c.rating is not None and c.rating<=2 and not c.review_replied: return "review_recovery"
    if days>=lapse_days and c.visits>=2: return "win_back"
    if days>=lapse_days: return "lapsed_new"
    return "active"

def draft(c: Client, seg: str):
    # Grounded: only uses fields present; never invents offers/prices.
    if seg=="review_recovery":
        return f"Hi {c.name}, sorry your last visit missed the mark. We'd like to make it right — reply here and our team will help."
    if seg in ("win_back","lapsed_new"):
        return f"Hi {c.name}, it's been a while since your last visit. Want us to find you a slot that works?"
    return ""

def run(clients, today):
    out=[]
    for c in clients:
        seg=segment(c,today)
        if seg=="active": continue
        out.append({"name":c.name,"segment":seg,"draft":draft(c,seg),
                    "send_gate":"human_review","reason":f"days_since_visit={(today-c.last_visit).days} visits={c.visits} rating={c.rating}"})
    return out

if __name__=="__main__":
    demo=[Client("Asha",date(2026,9,1),5,rating=5),Client("Ben",date(2026,12,1),3,rating=1,review_replied=False),Client("Cara",date(2026,12,10),4,rating=5)]
    for r in run(demo,date(2026,12,14)): print(r)
