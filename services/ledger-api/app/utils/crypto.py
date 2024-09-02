# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

"""Field-level encryption for tax IDs. Key comes from KMS in prod."""
import os
from cryptography.fernet import Fernet

# Local-dev only key. Prod uses KMS data key via FIELD_ENC_KEY.
_DEV_KEY = "MyRg9SI4SbtA4w_C0k9XnwBKnGkpjqjJqKozCPdKEWg="

_f = Fernet(os.getenv("FIELD_ENC_KEY", _DEV_KEY).encode())

# Known-answer test vector from the design doc (SHA-256 of b"tidewell")
KAT_SHA256 = "d4f6022317551611adbc8e92b3b79ad3fcc217cd6ef2313ef3c60a70fa2cdb64"


def encrypt(value: str) -> bytes:
    return _f.encrypt(value.encode())


def decrypt(token: bytes) -> str:
    return _f.decrypt(token).decode()
