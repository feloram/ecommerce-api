import json
import logging
import os

import redis
from redis.exceptions import RedisError


logger = logging.getLogger(__name__)

REDIS_URL = os.getenv(
    "REDIS_URL",
    "redis://127.0.0.1:6379/0",
)

CACHE_TTL = 60

redis_client = redis.Redis.from_url(
    REDIS_URL,
    decode_responses=True,
    socket_connect_timeout=1,
    socket_timeout=1,
)


def get_cached_data(key: str):
    """
    Return cached JSON data.
    Return None when the key does not exist or Redis is unavailable.
    """
    try:
        cached_value = redis_client.get(key)

        if cached_value is None:
            return None

        return json.loads(cached_value)

    except (RedisError, json.JSONDecodeError) as exc:
        logger.warning("Redis cache read failed for key %s: %s", key, exc)

        try:
            redis_client.delete(key)
        except RedisError:
            pass

        return None


def set_cached_data(key: str, data, ttl: int = CACHE_TTL) -> bool:
    """
    Store data as JSON with an expiration time.
    """
    try:
        serialized_data = json.dumps(data, default=str)

        redis_client.set(
            name=key,
            value=serialized_data,
            ex=ttl,
        )

        return True

    except (RedisError, TypeError, ValueError) as exc:
        logger.warning("Redis cache write failed for key %s: %s", key, exc)
        return False
