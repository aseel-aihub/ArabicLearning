"""Local invitation scaffold. Live issuance intentionally unavailable."""
import os, sqlite3, hashlib, hmac, secrets, time
from contextlib import contextmanager
from fastapi import FastAPI, HTTPException, Request
from starlette.concurrency import run_in_threadpool
from ocr import recognize, LIMIT
from pydantic import BaseModel, Field
app=FastAPI()
DB=os.getenv('INVITE_DB','invites.sqlite3')
@contextmanager
def db():
    c=sqlite3.connect(DB,timeout=10)
    try:
        with c:
            c.execute('CREATE TABLE IF NOT EXISTS invites (digest TEXT PRIMARY KEY, expires INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0)')
            yield c
    finally: c.close()
def digest(code):
    secret=os.environ.get('INVITE_HASH_SECRET')
    if not secret: raise RuntimeError('INVITE_HASH_SECRET missing')
    return hmac.new(secret.encode(),code.encode(),hashlib.sha256).hexdigest()
class Invite(BaseModel):
    code:str=Field(min_length=1,max_length=128)
@app.get('/health')
def health(): return {'status':'ok','live_enabled':False}
@app.post('/api/judge/redeem')
def redeem(invite:Invite,request:Request):
    if request.headers.get('origin') not in (None,os.getenv('WEB_ALLOWED_ORIGIN','http://localhost:5173'),'http://127.0.0.1:5173'): raise HTTPException(403,'Origin rejected')
    try:
        with db() as c: row=c.execute('SELECT expires,used FROM invites WHERE digest=?',(digest(invite.code),)).fetchone()
    except RuntimeError: raise HTTPException(503,'Invitation service not configured')
    if not row or row[0]<time.time() or row[1]: raise HTTPException(403,'Invalid, expired or used invitation')
    return {'valid':True,'live_enabled':False}
@app.post('/api/ocr')
async def ocr(request:Request):
    allowed={os.getenv('WEB_ALLOWED_ORIGIN','http://localhost:5173'),'http://127.0.0.1:5173'}
    if request.headers.get('origin') not in (None,*allowed): raise HTTPException(403,'Origin rejected')
    if os.getenv('SERVER_OCR_ENABLED','true').lower()!='true': raise HTTPException(503,'Server OCR disabled')
    if request.headers.get('content-type','').split(';')[0] not in {'image/png','image/jpeg','image/webp','image/gif','image/bmp'}: raise HTTPException(415,'Unsupported image type')
    data=bytearray()
    async for chunk in request.stream():
        if len(data)+len(chunk)>LIMIT: raise HTTPException(413,'Image too large')
        data.extend(chunk)
    try: return {'text':await run_in_threadpool(recognize,bytes(data))}
    except ValueError: raise HTTPException(400,'Invalid or unsupported image')
    except RuntimeError: raise HTTPException(503,'OCR unavailable or busy')

@app.post('/api/voice/token')
def token(): raise HTTPException(503,'Live voice is disabled; no credentials issued')
if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('command',choices=['create']);p.add_argument('--count',type=int,default=1);a=p.parse_args()
    if not 1<=a.count<=100: p.error('count must be 1–100')
    with db() as c:
        for _ in range(a.count):
            code=secrets.token_urlsafe(24);c.execute('INSERT INTO invites VALUES (?,?,0)',(digest(code),int(time.time())+86400*7));print(code)

# Internal reservation primitive for later provider integration; NOT connected to live endpoint.
def reserve_once(code:str,now=None):
    now=int(time.time() if now is None else now)
    with db() as c:
        result=c.execute('UPDATE invites SET used=1 WHERE digest=? AND used=0 AND expires>?',(digest(code),now))
        return result.rowcount==1

@app.post('/api/ai/speaking')
def speaking_evaluation_disabled():
    raise HTTPException(503,'AI speaking evaluation is not activated')

@app.post('/api/ai/vision')
def vision_disabled():
    raise HTTPException(503,'AI visual learning is not activated')
