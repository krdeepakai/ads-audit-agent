# Python AI Ads Audit Agent

This project is a beginner-friendly Python CLI agent that audits Google Ads or Meta Ads performance data using the OpenAI API.

It generates a professional report and saves it as `audit_report.md`.

## What This Agent Does

- Accepts either:
  - pasted ad account performance data (interactive mode), or
  - file input via `--file` (CSV/TXT/plain text)
- Uses OpenAI to analyze the data
- Identifies:
  - Wasted spend
  - Underperforming campaigns
  - Quick wins
  - Strategic recommendations
- Outputs KPI performance metrics scored out of **10,000**
- Saves the full report to `audit_report.md`

## Project Structure

- `main.py` - Main CLI script for data input, OpenAI analysis, and markdown output
- `.env` - Stores your API key (local secret file)
- `.env.example` - Template for environment variables
- `.cursorrules` - Rules for maintaining this agent in Cursor
- `benchmarks.md` - Performance comparison notes
- `sample_data.txt` - Mock Google Ads data for local testing
- `audit_report.md` - Example generated report
- `requirements.txt` - Python dependencies

## Setup Instructions

1. Create and activate a virtual environment:

```bash
python3 -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Add your OpenAI API key to `.env`:

```env
OPENAI_API_KEY=your_openai_api_key_here
```

## Usage

### Option A: Interactive Paste Mode

Run:

```bash
python main.py
```

Then paste your ad performance data and send EOF:
- macOS/Linux: `Ctrl + D`
- Windows: `Ctrl + Z`, then Enter

The script will save a report to:

```text
audit_report.md
```

### Option B: File Input Mode (CSV/TXT)

Run using a data file:

```bash
python main.py --file sample_data.txt
```

Run with explicit platform mode and custom output file:

```bash
python main.py --file sample_data.txt --platform google --output report_google.md
```

Run in Meta mode:

```bash
python main.py --file your_meta_export.csv --platform meta
```

### CLI Options

- `--file` Path to ad data file. If omitted, interactive paste mode is used.
- `--platform` Prompt mode: `auto`, `google`, or `meta`.
- `--model` OpenAI model name (default: `gpt-4o-mini`).
- `--output` Output markdown path (default: `audit_report.md`).

## Example Input (paste into terminal or save as file)

```text
Platform: Google Ads
Date Range: Last 30 Days

Campaign,Spend,Clicks,Impressions,Conversions,Revenue
Brand Search,1200,1800,32000,145,9800
Generic Search,5400,3100,87000,92,7600
Display Retargeting,1800,2400,220000,38,2100
Performance Max,6700,5200,410000,120,9900
```

## Example Output Sections

Your `audit_report.md` typically includes:
- Wasted Spend Analysis
- Underperforming Campaigns
- Quick Wins (7-Day Action Plan)
- 30/60/90 Day Recommendations
- KPI Scores (out of 10,000)
- Executive Summary

## Performance Metrics (Out of 10,000)

The agent asks the model to score the account on:

- Efficiency Score / 10,000
- Conversion Quality Score / 10,000
- Scaling Readiness Score / 10,000
- Creative Performance Score / 10,000
- Account Structure Score / 10,000

Scoring is model-driven and should be treated as decision support, not absolute truth.

## Troubleshooting

- **Missing API key error**: Add `OPENAI_API_KEY` to `.env`
- **No report generated**: Ensure you pasted non-empty ad data before EOF
- **OpenAI request error**: Check internet connection and API key validity
- **Wrong platform analysis**: Use `--platform google` or `--platform meta` explicitly

## Beginner Tips

- Start with a small 30-day export from Google Ads or Meta Ads.
- Keep your column names clear (Spend, Clicks, Conversions, Revenue, etc.).
- Re-run audits weekly to track improvement over time.

## Quick Test

You can test immediately with the included mock file:

```bash
python main.py --file sample_data.txt --platform google
```

After running, compare your generated report with the example in `audit_report.md`.
