import sys
from pathlib import Path
import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))
from transcript_scraper import load_transcript

def test_load_transcript_local_file(tmp_path):
    temp_file = tmp_path / "transcript.txt"
    temp_file.write_text("AAPL Q3 Earnings Call transcript text.", encoding="utf-8")
    
    content = load_transcript(str(temp_file))
    assert content == "AAPL Q3 Earnings Call transcript text."
