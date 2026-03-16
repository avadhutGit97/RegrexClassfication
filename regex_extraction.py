"""
Regex-based extraction of zip code and client name from user-provided text.

Client name logic:
  - Locate the phrase "PVT limited" (case-insensitive) in the content.
  - Take up to 10 characters immediately before it.
  - Split that segment by whitespace and join the non-empty tokens to form
    the client name.

Zip code logic:
  - Match a 6-digit Indian postal code  (e.g. 400001)  OR
    a 5-digit US zip code with an optional +4 extension (e.g. 90210 / 90210-1234).
"""

import re


# ---------------------------------------------------------------------------
# Regex patterns
# ---------------------------------------------------------------------------

# Client name: up to 10 word-characters/spaces (no punctuation) before "PVT limited"
CLIENT_NAME_PATTERN = re.compile(
    r"([\w\s]{1,10})\s*PVT\s+limited",
    re.IGNORECASE,
)

# Zip code: 6-digit Indian OR 5-digit US (with optional -XXXX extension).
# Note: this pattern matches any standalone 5/6-digit number; results should
# be validated in context if the input may contain other numeric IDs.
ZIP_CODE_PATTERN = re.compile(
    r"\b(\d{6}|\d{5}(?:-\d{4})?)\b"
)


# ---------------------------------------------------------------------------
# Extraction functions
# ---------------------------------------------------------------------------

def extract_client_name(content: str) -> str | None:
    """Return the client name found before 'PVT limited', or None."""
    match = CLIENT_NAME_PATTERN.search(content)
    if not match:
        return None
    raw = match.group(1)
    # Split the captured segment by whitespace and keep non-empty tokens
    tokens = [t for t in raw.split() if t]
    return " ".join(tokens) if tokens else None


def extract_zip_code(content: str) -> str | None:
    """Return the first zip code found in *content*, or None."""
    match = ZIP_CODE_PATTERN.search(content)
    return match.group(1) if match else None


def extract_all(content: str) -> dict:
    """Extract both client name and zip code and return them in a dict."""
    return {
        "client_name": extract_client_name(content),
        "zip_code": extract_zip_code(content),
    }


# ---------------------------------------------------------------------------
# CLI entry-point
# ---------------------------------------------------------------------------

def main() -> None:
    print("=== Regex Extraction Tool ===")
    print("Enter the content (press Enter twice to finish):\n")

    lines = []
    while True:
        line = input()
        if line == "":
            break
        lines.append(line)

    content = "\n".join(lines)
    result = extract_all(content)

    print("\n--- Extraction Results ---")
    print(f"Client Name : {result['client_name'] or 'Not found'}")
    print(f"Zip Code    : {result['zip_code'] or 'Not found'}")


if __name__ == "__main__":
    main()
