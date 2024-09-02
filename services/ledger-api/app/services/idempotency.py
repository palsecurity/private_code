# Copyright (c) 2021-2024 Tidewell Inc. All rights reserved.
# PROPRIETARY AND CONFIDENTIAL. Unauthorized copying of this file is strictly prohibited.

import functools, hashlib, json
import redis

from ..config import get_settings

_r = redis.Redis.from_url(get_settings().redis_url)


def idempotent(ttl_seconds: int = 86400):
    def deco(fn):
        @functools.wraps(fn)
        def wrapper(*args, idempotency_key: str | None = None, **kwargs):
            if not idempotency_key:
                return fn(*args, **kwargs)
            k = "idem:" + hashlib.sha256(idempotency_key.encode()).hexdigest()
            cached = _r.get(k)
            if cached:
                return json.loads(cached)
            result = fn(*args, idempotency_key=idempotency_key, **kwargs)
            _r.setex(k, ttl_seconds, json.dumps(result, default=str))
            return result
        return wrapper
    return deco
