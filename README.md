# Financial Earning Call Scraper: Transcript Summary Sketch, Honest Limits

A small Python sketch that loads an earnings call transcript from a page address or a local text file, strips page furniture, asks a language model at temperature 0.2 for a four section Markdown report covering executive summary and revenue guidance, forward-looking growth statements, executive tone and risk factors, and saves the report.

Write-up with honest limits: https://muhammadrauf.com/financial-earning-call-scraper-earnings-transcript-summary/

## Honest scope

- Credit: bold not financial advice disclaimer before anything runs, temperature 0.2, honest exits on missing key, empty transcript, non-200 fetch and provider failure, local file fallback for paywalled transcripts.
- It does not start as committed. The analyser file has a stray trailing word and does not compile, verified. The single test imports only the scraper, so nothing caught it. Remove that word first, then use the module command below.
- The cut removes the part being judged. Only the first 15,000 characters reach the model, no chunking or section detection, so on a real call the question and answer exchange is cut off and tone is judged from prepared remarks. Verified with guidance placed at the end of a 20,000 character transcript: it never arrived. Truncation is not stated in the saved report, and the 1,000 token reply cap has no finish reason check.
- Anything that loads is a transcript. No ticker lookup exists, one hand supplied address or file. A PDF is read as garbled bytes with replacement characters, verified. A directory or mistyped filename is fetched as a web address, a private local address and a file scheme address are accepted, verified. A paywall sign-in page returning success is accepted as the transcript, verified. Spoofed old Chrome user agent, robots ignored, no content type, size, minimum length, speaker or company check, structured data stripped with script tags.
- Guidance figures nobody checks. The prompt asks for no quoted evidence, speaker attribution or not stated answer, and never forbids investment recommendations. An invented buy recommendation with a 999 billion guidance figure was accepted verbatim, verified. Empty reply saves an empty report with a celebration, transcript text reaches the model unfenced, disclaimer is not saved into the report file, source company and quarter are recorded nowhere, existing report silently overwritten. README and licence were empty, MIT added.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Financial-Earning-Call-Scraper.git
cd Financial-Earning-Call-Scraper
pip install -r requirements.txt
# Create a .env file with OPENAI_API_KEY, save a transcript as transcript.txt, then:
python -m src.financial_analyzer transcript.txt -o earnings_summary.md
```

## Testing

Checked 28 December 2026. Scraper and test compile, analyser does not compile as committed because of a stray trailing word, verified. Behaviour past that verified by direct execution on a temporary copy with only that word removed and stubbed dependencies, covering PDF read as garbled text, directory and missing path treated as web addresses, 403 exit, paywall sign-in page accepted, private local and file scheme addresses accepted, missing key exit, 15,000 character truncation losing end guidance, invented buy advice accepted verbatim, empty reply, null reply and provider failure. Existing test suite not run, pytest and runtime libraries not installed. No live transcript site or model call made.

## Build order

1. Remove the stray word, add a compile check, one test importing the entry point.
2. Chunk by speaker section, always include Q and A, state coverage in the report.
3. Parse PDF properly or refuse it, reject sign-in and paywall pages, minimum content and speaker checks.
4. Validate address scheme, refuse private targets, respect robots, stop spoofing a browser.
5. Quoted evidence with speaker names for every guidance figure, not stated allowed, numbers checked against transcript.
6. No buy, sell or price target language, fenced transcript text, disclaimer and source saved inside the report.
7. Finish reason check, empty report rejected, output folders created, no silent overwrite.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Keep the disclaimer, evidence checks and honest limits explicit in any change.

## License

MIT, see [LICENSE](LICENSE).
