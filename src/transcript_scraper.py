"""
Day 046 - Financial Earning Call Scraper
src/transcript_scraper.py

Handles downloading earnings transcripts from URLs or loading copied local text files.
"""

import requests
from bs4 import BeautifulSoup
from pathlib import Path
from typing import Optional

def load_transcript(source: str) -> Optional[str]:
    """
    If source is a URL, fetches and cleans HTML content.
    If source is a local file path, reads it.
    """
    # Check if local path
    local_path = Path(source)
    if local_path.exists() and local_path.is_file():
        return local_path.read_text(encoding="utf-8", errors="replace")
        
    # Treat as URL
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(source, headers=headers, timeout=10)
        if response.status_code != 200:
            print(f"⚠️ Failed to fetch URL. Status code: {response.status_code}")
            return None
            
        soup = BeautifulSoup(response.content, "html.parser")
        for s in soup(["script", "style", "nav", "footer", "header", "aside"]):
            s.decompose()
            
        return soup.get_text(separator="\n").strip()
    except Exception as e:
        print(f"⚠️ Connection error fetching {source}: {e}")
        return None
