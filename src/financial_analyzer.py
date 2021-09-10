"""
Day 046 - Financial Earning Call Scraper
src/financial_analyzer.py

Queries OpenAI to extract forward-looking statements, executive tone, and metrics.
CLI entry point.
"""

import os
import sys
import argparse
from pathlib import Path
import openai
from dotenv import load_dotenv

from .transcript_scraper import load_transcript

load_dotenv()

def analyze_transcript(transcript_text: str) -> str:
    """Sends transcript chunk to OpenAI and returns structured financial summary."""
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("Error: OPENAI_API_KEY not set.")
        sys.exit(1)
        
    client = openai.OpenAI(api_key=key)
    
    # Truncate transcript to save tokens
    max_chars = 15000
    if len(transcript_text) > max_chars:
        transcript_text = transcript_text[:max_chars] + "\n...[TRUNCATED]"
        
    system_prompt = (
        "You are an expert Financial Analyst. Read the provided earnings call transcript and extract key findings.\n"
        "Output a clean Markdown report with exactly these sections:\n"
        "# Earnings Call Summary\n"
        "## Executive Summary & Revenue Guidance\n"
        "## Forward-Looking Growth Statements\n"
        "## Executive Tone & Q&A Sentiments (Assess if executives sounded confident or defensive)\n"
        "## Risk Factors Mentioned"
    )
    
    try:
        response = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": transcript_text}
            ],
            temperature=0.2,
            max_tokens=1000
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        print(f"❌ OpenAI Analysis failed: {e}")
        sys.exit(1)

def main():
    parser = argparse.ArgumentParser(description="Financial Earning Call Scraper & Analyst")
    parser.add_argument("source", help="URL or local path to the earnings transcript (.txt).")
    parser.add_argument("--output", "-o", type=Path, default=Path("earnings_summary.md"), help="Path to write report.")
    
    args = parser.parse_args()
    
    print("⚠️ LEGAL DISCLAIMER: This tool outputs AI-generated summaries. It is NOT financial advice. Do not trade based solely on this data.\n")
    
    print(f"📂 Loading transcript from: {args.source}...")
    transcript = load_transcript(args.source)
    
    if not transcript or not transcript.strip():
        print("❌ Error: Transcript is empty or could not be loaded.")
        sys.exit(1)
        
    print("🧠 Analyzing transcript and extracting financial metrics via AI...")
    summary = analyze_transcript(transcript)
    
    args.output.write_text(summary, encoding="utf-8")
    
    print("\n" + "="*50)
    print("📈 AI FINANCIAL SUMMARY")
    print("="*50)
    print(summary)
    print("="*50)
    print(f"\n🎉 Analysis completed! Report saved to: {args.output}")

if __name__ == "__main__":
    main()
 Maroon
