# Local Business Retention Agent

Forward-deployed style workflow for appointment-based local businesses
(salons, spas, wellness studios): the point where a marketing platform
meets a customer's real tools and data.

- **Integration health check** — validates booking/review exports from
  customer systems before trusting them (missing fields, bad ratings).
- **Segmentation** — review-recovery (unreplied ≤2★) takes priority over
  win-back (lapsed ≥45 days, ≥2 visits) and lapsed-new clients.
- **Grounded drafts** — win-back / recovery messages use only fields
  present in the record; no invented offers, prices, or claims.
- **Human send-gate** — every draft is queued for human review with its
  reason (days since visit, visits, rating); nothing auto-sends.

Deterministic Python core (no LLM call is claimed); `draft()` is the seam
where an LLM drafter can be plugged in behind the same gate.

Run: `python3 main.py` · Evals: `python3 eval.py` (12/12, incl. held-out boundary cases)

Built by Amit Sahu — IIT Madras, Data Science and AI.
