#!/usr/bin/env python3
"""
AdTextEmbedder: Embed contextual ads into articles using LLMs.

Usage:
  python3 main.py --input article.md --output article_with_ads.md --sponsor "Acme Corp"
"""

import argparse
import re
from typing import Optional

# Mock LLM integration (replace with actual API calls in production)
def generate_sponsored_segment(context: str, sponsor: str) -> str:
    """Generate a sponsored segment based on article context."""
    return f"\n> **Sponsored by {sponsor}:** This segment is dynamically generated to fit the article's context. For example, if the article discusses productivity, the ad might suggest a productivity tool."


def embed_ads(input_text: str, sponsor: str, ad_frequency: int = 3) -> str:
    """Embed ads into the article at regular intervals."""
    paragraphs = input_text.split('\n\n')
    for i in range(ad_frequency - 1, len(paragraphs), ad_frequency):
        context = paragraphs[i - 1] if i > 0 else paragraphs[i]
        ad = generate_sponsored_segment(context, sponsor)
        paragraphs.insert(i + 1, ad)
    return '\n\n'.join(paragraphs)


def main():
    parser = argparse.ArgumentParser(description="Embed contextual ads into articles.")
    parser.add_argument("--input", required=True, help="Input file (Markdown or plain text)")
    parser.add_argument("--output", required=True, help="Output file")
    parser.add_argument("--sponsor", required=True, help="Sponsor name (e.g., 'Acme Corp')")
    parser.add_argument(
        "--ad-frequency",
        type=int,
        default=3,
        help="Frequency of ads (e.g., every 3 paragraphs)"
    )
    args = parser.parse_args()

    with open(args.input, 'r') as f:
        input_text = f.read()

    output_text = embed_ads(input_text, args.sponsor, args.ad_frequency)

    with open(args.output, 'w') as f:
        f.write(output_text)
    print(f"Ads embedded successfully. Output saved to {args.output}")


if __name__ == "__main__":
    main()