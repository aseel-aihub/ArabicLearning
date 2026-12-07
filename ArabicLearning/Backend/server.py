"""Loopback-only development credential broker. Do not publish this server."""
import os, secrets, time, threading
from collections import deque
from pathlib import Path
from fastapi import FastAPI, Header, HTTPException, Response
import httpx
from dotenv import load_dotenv
load_dotenv(Path(__file__).with_name('.env'))
app = FastAPI(docs_url=None, redoc_url=None, openapi_url=None)
issued = deque(); lock = threading.Lock()
@app.get('/health')
def health(): return {'status':'ok'}
@app.post('/token')
def token(response: Response, authorization: str = Header(default='')):
    code = os.getenv('LOCAL_ACCESS_CODE','')
    if len(code)<24 or not secrets.compare_digest(authorization, 'Bearer '+code):
        raise HTTPException(401,'Unauthorized')
    key, agent = os.getenv('ELEVENLABS_API_KEY',''), os.getenv('ELEVENLABS_AGENT_ID','')
    if not key or key.startswith('YOUR_') or not agent.startswith('agent_'):
        raise HTTPException(503,'Configure credentials locally')
    with lock:
        now=time.monotonic()
        while issued and now-issued[0]>=3600: issued.popleft()
        if len(issued)>=6 or (issued and now-issued[-1]<15): raise HTTPException(429,'Local token issuance limit')
        issued.append(now)
    try:
        result=httpx.get('https://api.elevenlabs.io/v1/convai/conversation/token',params={'agent_id':agent},headers={'xi-api-key':key},timeout=12,follow_redirects=False)
        if result.status_code==429: raise HTTPException(429,'Provider quota or rate limit')
        if result.status_code!=200: raise HTTPException(502,'Provider rejected request')
        value=result.json().get('token')
        if not isinstance(value,str) or not value: raise HTTPException(502,'Invalid provider response')
    except (httpx.HTTPError, ValueError): raise HTTPException(502,'Provider unavailable')
    response.headers['Cache-Control']='no-store'
    return {'token':value}
