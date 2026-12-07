from dotenv import dotenv_values
import httpx
from pathlib import Path
cfg=dotenv_values(Path(__file__).with_name('.env'))
r=httpx.post('http://127.0.0.1:8765/token',headers={'Authorization':'Bearer '+(cfg.get('LOCAL_ACCESS_CODE') or '')},timeout=20)
print('HTTP',r.status_code,'token received:',r.status_code==200 and bool(r.json().get('token')))
