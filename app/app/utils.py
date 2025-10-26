# app/app/utils.py
import re
from typing import Optional

def normalize_phone(phone: Optional[str]) -> Optional[str]:
    """
    Strip non-digits and keep last 10 digits (simple normalization).
    Returns None if no digits found.
    """
    if phone is None:
        return None
    digits = re.sub(r'\D', '', str(phone))
    if not digits:
        return None
    if len(digits) > 10:
        digits = digits[-10:]
    return digits
