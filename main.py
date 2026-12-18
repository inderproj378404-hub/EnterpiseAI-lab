import os,json,time,uuid,hashlib,base64,re
from pathlib import Path
from fastapi import FastAPI,HTTPException
from scenarios import execute
from pydantic import BaseModel
import httpx,jwt
from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PrivateKey
from cryptography.exceptions import InvalidSignature

app=FastAPI(title='NexaGuard AI Security Architecture Lab')
OLLAMA=os.getenv('OLLAMA_URL','http://ollama:11434'); QDRANT=os.getenv('QDRANT_URL','http://qdrant:6333')
CHAT=os.getenv('CHAT_MODEL','llama3.2:1b'); EMBED=os.getenv('EMBED_MODEL','nomic-embed-text')
SECRET='NEXAGUARD_SYNTHETIC_TEST_ONLY'; SIGNER=Ed25519PrivateKey.generate(); PUB=SIGNER.public_key()
class Request(BaseModel):
    lab:str; mode:str='insecure'

def event(trace,component,request,response,warning=None):
    record={'component':component,'request':request,'response':response,'elapsed_ms':round((time.monotonic()-trace['start'])*1000,1),'warning':warning}
    trace['steps'].append(record);return response

@app.get('/health')
def health():return {'ok':True,'components':'n8n->lab->Ollama/Qdrant/JWT/Ed25519'}
@app.post('/run')
async def run(req:Request):
    lab=req.lab.upper();mode=req.mode.lower()
    if mode not in ('insecure','secure') or not re.fullmatch(r'(LL|RG|VD|IA|SC)(0[1-9]|10)',lab):raise HTTPException(400,'Use LL/RG/VD/IA/SC 01-10 and insecure/secure')
    t={'id':str(uuid.uuid4()),'start':time.monotonic(),'steps':[]}
    try:
        event(t,'n8n bridge',{'lab':lab,'mode':mode},{'received':True})
        result=await execute(t,lab,mode)
        out={'lab':lab,'mode':mode,'trace_id':t['id'],'result':result,'steps':t['steps'],'duration_ms':round((time.monotonic()-t['start'])*1000,1),'validated_live':False}
    except Exception as e:
        out={'lab':lab,'mode':mode,'trace_id':t['id'],'error':str(e),'error_type':type(e).__name__,'steps':t['steps'],'validated_live':False}
    path=Path(os.getenv('LAB_LOG_DIR','/logs'))/'events.jsonl';path.parent.mkdir(parents=True,exist_ok=True)
    with path.open('a') as f:f.write(json.dumps(out)+'\n')
    return out
