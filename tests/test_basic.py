from pathlib import Path
from src.my_bills.main import list_bills
import tempfile

def test_list_bills(tmp_path: Path):
    d = tmp_path / "bills"
    d.mkdir()
    (d / "a.txt").write_text("Conta 1")
    (d / "b.txt").write_text("Conta 2")
    res = list_bills(d)
    assert res["count"] == 2
