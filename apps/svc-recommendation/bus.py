import os, json
from redis import Redis
REDIS_URL = os.getenv("REDIS_URL","redis://redis:6379/0")
EVENTS = os.getenv("EVENTS_STREAM","events:notifications")
redis = Redis.from_url(REDIS_URL)
def publish(kind:str, payload:dict):
    data = json.dumps({"kind": kind, "payload": payload})
    redis.rpush(EVENTS, data)
