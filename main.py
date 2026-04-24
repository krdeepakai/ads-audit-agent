"""
AI Ads Audit Agent
------------------
This script accepts raw Google Ads or Meta Ads performance data as text input,
sends it to OpenAI for analysis, and writes a professional markdown audit report.
"""

from __future__ import annotations

import argparse
import os
from datetime import datetime

from dotenv import load_dotenv
from openai import OpenAI


def collect_ad_data_from_terminal() -> str:
    """
    Collect multiline ad data from the user.

    The user can paste CSV-like data, exported report text, or notes.
    Input ends when the user types EOF (Unix/macOS: Ctrl+D, Windows: Ctrl+Z then Enter).
    """
    print("\nPaste your Google Ads or Meta Ads performance data below.")
    print("When done, press Ctrl+D (macOS/Linux) or Ctrl+Z then Enter (Windows).\n")

    lines: list[str] = []
    try:
        while True:
            lines.append(input())
    except EOFError:
        pass

    return "\n".join(lines).strip()


def read_ad_data_from_file(file_path: str) -> str:
    """
    Read ad data from a user-provided file path.
    This supports CSV, TXT, and any plain-text export format.
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Input file not found: {file_path}")

    with open(file_path, "r", encoding="utf-8") as file:
        content = file.read().strip()

    if not content:
        raise ValueError(f"Input file is empty: {file_path}")

    return content


def parse_arguments() -> argparse.Namespace:
    """
    Parse optional command-line arguments for flexible usage.
    """
    parser = argparse.ArgumentParser(
        description="AI Ads Audit Agent for Google Ads and Meta Ads"
    )
    parser.add_argument(
        "--file",
        type=str,
        default="",
        help="Optional input file path (CSV/TXT). If omitted, interactive paste mode is used.",
    )
    parser.add_argument(
        "--platform",
        type=str,
        default="auto",
        choices=["auto", "google", "meta"],
        help="Ad platform mode for prompt tuning: auto, google, or meta.",
    )
    parser.add_argument(
        "--model",
        type=str,
        default="gpt-4o-mini",
        help="OpenAI model to use for report generation.",
    )
    parser.add_argument(
        "--output",
        type=str,
        default="audit_report.md",
        help="Output markdown report path.",
    )
    return parser.parse_args()


def build_platform_instructions(platform: str) -> str:
    """
    Return platform-specific guidance so the model evaluates correctly.
    """
    if platform == "google":
        return (
            "Platform mode: Google Ads.\n"
            "Focus on campaign types (Search, PMax, Display, YouTube), "
            "keyword quality, search terms, match types, bidding strategy alignment, "
            "asset group quality, and conversion tracking integrity."
        )
    if platform == "meta":
        return (
            "Platform mode: Meta Ads.\n"
            "Focus on campaign objective alignment, audience overlap, creative fatigue, "
            "placement efficiency, learning phase stability, pixel/CAPI quality, and "
            "funnel drop-offs by stage."
        )
    return (
        "Platform mode: Auto-detect.\n"
        "Infer whether data is from Google Ads, Meta Ads, or mixed sources, "
        "then apply the most relevant framework."
    )


def build_audit_prompt(ad_data: str, platform: str) -> str:
    """
    Build a clear, structured prompt for the model so the output is consistent.
    """
    return f"""
You are a senior paid media strategist.
Analyze the following ad account performance data and produce a professional audit report.

{build_platform_instructions(platform)}

Requirements:
1) Identify wasted spend with reasons and estimated impact.
2) Identify underperforming campaigns/ad sets/ad groups.
3) Highlight quick wins (actions possible in 7 days).
4) Provide strategic recommendations for 30/60/90 days.
5) Include KPI scoring out of 10,000 for:
   - Efficiency Score
   - Conversion Quality Score
   - Scaling Readiness Score
   - Creative Performance Score
   - Account Structure Score
6) End with an "Executive Summary" section.

Output format:
- Markdown with clear headings and bullet points.
- Keep tone professional and concise.

Ad Data:
{ad_data}
""".strip()


def generate_audit_report(
    ad_data: str, platform: str = "auto", model: str = "gpt-4o-mini"
) -> str:
    """
    Send data to OpenAI and return the generated markdown report.
    """
    client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    system_message = (
        "You are an expert PPC auditor specializing in Google Ads and Meta Ads."
    )
    user_prompt = build_audit_prompt(ad_data, platform=platform)

    response = client.responses.create(
        model=model,
        input=[
            {"role": "system", "content": system_message},
            {"role": "user", "content": user_prompt},
        ],
        temperature=0.3,
    )

    return response.output_text.strip()


def save_markdown_report(report_markdown: str, output_path: str = "audit_report.md") -> None:
    """
    Save the generated markdown report to disk.
    """
    header = (
        "# AI Ads Audit Report\n\n"
        f"_Generated on {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}_\n\n"
    )

    with open(output_path, "w", encoding="utf-8") as file:
        file.write(header + report_markdown + "\n")


def main() -> None:
    """
    Program entry point.
    """
    load_dotenv()
    args = parse_arguments()

    if not os.getenv("OPENAI_API_KEY"):
        raise ValueError(
            "OPENAI_API_KEY is missing. Add it to your .env file before running."
        )

    ad_data = (
        read_ad_data_from_file(args.file)
        if args.file
        else collect_ad_data_from_terminal()
    )
    if not ad_data:
        raise ValueError("No ad data was provided. Please provide input and try again.")

    print("\nAnalyzing ad data with OpenAI...\n")
    report = generate_audit_report(ad_data, platform=args.platform, model=args.model)
    save_markdown_report(report, output_path=args.output)
    print(f"Done. Your report has been saved to {args.output}")


if __name__ == "__main__":
    main()
