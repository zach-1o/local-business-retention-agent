from datetime import date
from main import Client, run
def test_run_gates():
    out=run([Client("A",date(2026,9,1),5)],date(2026,12,14))
    assert out and out[0]["send_gate"]=="human_review"
