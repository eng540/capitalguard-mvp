import os, ccxt

def get_client():
    key = os.getenv(BINANCE_API_KEY)
    sec = os.getenv(BINANCE_API_SECRET)
    testnet = os.getenv(BINANCE_TESTNET,true).lower() == true
    ex = ccxt.binance({"apiKey": key, "secret": sec, "enableRateLimit": True})
    if testnet:
        ex.set_sandbox_mode(True)
    return ex
