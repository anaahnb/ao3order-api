import re

_AO3_WORK_RE = re.compile(
    r"^https?://(?:www\.)?(?:archiveofourown\.[a-z]+|ao3\.org)/works/(\d+)",
    re.IGNORECASE,
)

def parse_ao3_url(url: str) -> tuple[int, str]:
    match = _AO3_WORK_RE.match(url.strip())
    if not match:
        raise ValueError("Link inválido. Use o endereço de uma obra do AO3 (…/works/123456).")
    work_id = int(match.group(1))
    return work_id, f"https://archiveofourown.org/works/{work_id}"
