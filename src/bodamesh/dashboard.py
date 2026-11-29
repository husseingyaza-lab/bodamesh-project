"""Dependency-free local dashboard/API for hospital message database."""
from http.server import BaseHTTPRequestHandler,ThreadingHTTPServer
import argparse,json
from .store import MessageStore
from .protocol import Message

def ingest_message(raw: str, store: MessageStore) -> dict:
    """Validate and persist a message; return an ACK only after SQLite commit."""
    message=Message.from_json(raw); message.validate()
    inserted=store.put(message,"received")
    if inserted:
        store.mark(message.message_id,"delivered")
        return {"ack":True,"status":"stored","message_id":message.message_id}
    return {"ack":True,"status":"duplicate","message_id":message.message_id}

PAGE='''<!doctype html><html><head><meta charset="utf-8"><meta name="viewport" content="width=device-width"><title>Boda-Mesh Dashboard</title><style>body{font:16px system-ui;max-width:1100px;margin:32px auto;padding:0 16px;background:#f5f7fa;color:#172033}.muted{color:#596579}.cards{display:flex;gap:12px;flex-wrap:wrap}.card,section{background:white;border:1px solid #dce2ea;border-radius:12px;padding:16px;margin:12px 0}.card{min-width:120px}table{width:100%;border-collapse:collapse}td,th{text-align:left;padding:9px;border-bottom:1px solid #e4e8ef;font-size:14px}code{overflow-wrap:anywhere}</style></head><body><h1>Boda-Mesh</h1><p class="muted">Offline hospital logistics reporting · local network only</p><div id="summary" class="cards"></div><section><h2>Received stock reports</h2><div id="reports">Loading...</div></section><p class="muted">Prototype only. Use synthetic data; do not enter patient-identifiable information.</p><script>
async function refresh(){
 const d=await(await fetch('/api/records')).json(),c=d.counts||{};
 const summary=document.getElementById('summary');summary.replaceChildren();
 for(const key of ['delivered','received','queued','rejected']){
  const card=document.createElement('div');card.className='card';
  const count=document.createElement('b');count.textContent=String(c[key]||0);
  const label=document.createElement('div');label.textContent=key;
  card.append(count,label);summary.append(card);
 }
 const reports=document.getElementById('reports');reports.replaceChildren();
 const rows=d.records.filter(x=>x.message.message_type==='stock_report');
 if(!rows.length){reports.textContent='No reports received yet.';return;}
 const table=document.createElement('table'),head=document.createElement('tr');
 for(const label of ['Facility','Created','Items','Status']){const th=document.createElement('th');th.textContent=label;head.append(th);}
 table.append(head);
 for(const record of rows){
  const tr=document.createElement('tr');
  const values=[record.message.payload.facility_id||'—',new Date(record.message.created_at*1000).toLocaleString(),String((record.message.payload.items||[]).length),record.status];
  for(const value of values){const td=document.createElement('td');td.textContent=String(value);tr.append(td);}
  table.append(tr);
 }
 reports.append(table);
}
refresh();setInterval(refresh,5000)
</script></body></html>'''
class Handler(BaseHTTPRequestHandler):
    store=None
    def do_POST(self):
        if self.path!="/api/messages": self.send_error(404); return
        try:
            length=int(self.headers.get("Content-Length","0"))
            if length<=0 or length>65536: raise ValueError("invalid request size")
            payload=ingest_message(self.rfile.read(length).decode("utf-8"),self.store)
            status=201 if payload["status"]=="stored" else 200
            body=json.dumps(payload).encode()
            self.send_response(status); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
        except (ValueError,UnicodeDecodeError,TypeError) as exc:
            body=json.dumps({"ack":False,"error":str(exc)}).encode()
            self.send_response(400); self.send_header("Content-Type","application/json"); self.send_header("Content-Length",str(len(body))); self.end_headers(); self.wfile.write(body)
    def do_GET(self):
        if self.path=="/" or self.path.startswith("/?"): body,kind=PAGE.encode(),"text/html; charset=utf-8"
        elif self.path=="/api/records": body=json.dumps({"records":self.store.all_records(),"counts":self.store.counts()}).encode(); kind="application/json"
        elif self.path=="/health": body=b'{"status":"ok","mode":"local-offline"}'; kind="application/json"
        else: self.send_error(404); return
        self.send_response(200); self.send_header("Content-Type",kind); self.send_header("Content-Length",str(len(body))); self.send_header("Cache-Control","no-store"); self.end_headers(); self.wfile.write(body)
    def log_message(self,fmt,*args): print("[dashboard]",fmt%args)
def main():
    p=argparse.ArgumentParser(); p.add_argument("--db",default="hospital.sqlite3"); p.add_argument("--host",default="127.0.0.1"); p.add_argument("--port",type=int,default=8080); p.add_argument("--allow-remote",action="store_true",help="Permit non-loopback binding on an isolated trusted network only; this prototype has no authentication."); a=p.parse_args()
    if a.host not in {"127.0.0.1","localhost","::1"} and not a.allow_remote: p.error("non-loopback binding requires --allow-remote; the prototype dashboard has no authentication")
    if a.allow_remote: print("WARNING: dashboard API has no authentication; use only on an isolated trusted test network.")
    Handler.store=MessageStore(a.db); server=ThreadingHTTPServer((a.host,a.port),Handler); print("Dashboard: http://%s:%s"%(a.host,a.port))
    try: server.serve_forever()
    except KeyboardInterrupt: pass
    finally: server.server_close()
if __name__=="__main__": main()
