import os, json, time, requests
from redis import Redis

REDIS_URL = os.getenv("REDIS_URL","redis://redis:6379/0")
EVENTS = os.getenv("EVENTS_STREAM","events:notifications")
BOT = os.getenv("TELEGRAM_BOT_TOKEN")
CHAT = os.getenv("TELEGRAM_CHAT_ID")

redis = Redis.from_url(REDIS_URL)

TPL = (
    "\uD83D\uDD14 توصية جديدة: *{symbol}* ({side})\n"
    "• دخول: `{entry}` | هدف: `{tp}` | وقف: `{sl}`"
)

def loop():
    while True:
        msg = redis.blpop(EVENTS, timeout=1)
        if not msg:
            continue
        _, raw = msg
        evt = json.loads(raw)
        if evt.get("kind") == "recommendation.created":
            p = evt["payload"]
            text = TPL.format(**p)
            requests.post(
                f"https://api.telegram.org/bot{BOT}/sendMessage",
                json={"chat_id": CHAT, "text": text, "parse_mode": "Markdown"}, timeout=10
            )
        time.sleep(0.1)

if __name__ == "__main__":
    loop()
