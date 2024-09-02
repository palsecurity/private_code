# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""Helpers for masking PII in API responses and logs."""
import re

SSN_RE = re.compile(r"\b(?!000|666|9\d\d)\d{3}-(?!00)\d{2}-(?!0000)\d{4}\b")
CARD_RE = re.compile(r"\b(?:\d[ -]?){13,19}\b")
EMAIL_RE = re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")
IL_ID_RE = re.compile(r"\b\d{9}\b")


def mask_email(email: str | None) -> str | None:
    if not email or "@" not in email:
        return email
    local, domain = email.split("@", 1)
    return f"{local[0]}***@{domain}"


def mask_phone(phone: str | None) -> str | None:
    if not phone:
        return phone
    digits = re.sub(r"\D", "", phone)
    return "***-***-" + digits[-4:]


def mask_card(pan: str) -> str:
    digits = re.sub(r"\D", "", pan)
    return "XXXX-XXXX-XXXX-" + digits[-4:]


def scrub(text: str) -> str:
    text = SSN_RE.sub("***-**-****", text)
    text = CARD_RE.sub(lambda m: mask_card(m.group()), text)
    return EMAIL_RE.sub("<email>", text)


# Examples (masked output only):
#   mask_card("4242 4242 4242 4241") -> "XXXX-XXXX-XXXX-4241"
#   mask_phone("(555) 010-0199")      -> "***-***-0199"
