import time
from fastapi import HTTPException

fails = {}

def check(who):
    recent = [t for t in fails.get(who, []) if time.time() - t < 300]
    fails[who] = recent
    if len(recent) >= 5:
        raise HTTPException(429, "Too many attempts. Try again in 5 minutes.")

def failed(who):
    fails.setdefault(who, []).append(time.time())
