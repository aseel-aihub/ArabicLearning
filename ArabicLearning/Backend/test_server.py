import server
from fastapi.testclient import TestClient
import httpx
import pytest
@pytest.fixture(autouse=True)
def setup(monkeypatch):
    server.issued.clear()
    monkeypatch.setenv('LOCAL_ACCESS_CODE','x'*32)
    monkeypatch.setenv('ELEVENLABS_API_KEY','fake-test-key')
    monkeypatch.setenv('ELEVENLABS_AGENT_ID','agent_test')
c=TestClient(server.app); h={'Authorization':'Bearer '+'x'*32}
def test_health(): assert c.get('/health').status_code==200
def test_denied(): assert c.post('/token').status_code==401
def test_missing(monkeypatch):
    monkeypatch.setenv('ELEVENLABS_API_KEY','YOUR_API_KEY_HERE'); assert c.post('/token',headers=h).status_code==503
def test_token(monkeypatch):
    def fake(url,**kw):
        assert kw['params']=={'agent_id':'agent_test'}; return httpx.Response(200,json={'token':'test-token'})
    monkeypatch.setattr(server.httpx,'get',fake); r=c.post('/token',headers=h); assert r.json()=={'token':'test-token'}; assert r.headers['cache-control']=='no-store'; assert c.post('/token',headers=h).status_code==429
def test_quota(monkeypatch):
    monkeypatch.setattr(server.httpx,'get',lambda *a,**k:httpx.Response(429)); assert c.post('/token',headers=h).status_code==429
def test_invalid(monkeypatch):
    monkeypatch.setattr(server.httpx,'get',lambda *a,**k:httpx.Response(200,json={})); assert c.post('/token',headers=h).status_code==502
