"""SQLite-backed durable queue and hospital message store."""
import sqlite3,time
from .protocol import Message
class MessageStore:
 def __init__(self,path="bodamesh.sqlite3"):
  self.path=str(path); self._init()
 def _connect(self):
  db=sqlite3.connect(self.path); db.execute("PRAGMA journal_mode=WAL"); db.execute("PRAGMA foreign_keys=ON"); return db
 def _init(self):
  with self._connect() as db:
   db.execute("CREATE TABLE IF NOT EXISTS messages (message_id TEXT PRIMARY KEY, body TEXT NOT NULL, status TEXT NOT NULL, received_at REAL NOT NULL, last_error TEXT)")
   db.execute("CREATE INDEX IF NOT EXISTS idx_messages_status ON messages(status)")
 def put(self,message,status="queued"):
  message.validate()
  raw=message.to_json()
  with self._connect() as db:
   cur=db.execute("INSERT OR IGNORE INTO messages VALUES (?, ?, ?, ?, NULL)",(message.message_id,raw,status,time.time()))
   if cur.rowcount==1: return True
   existing=db.execute("SELECT body FROM messages WHERE message_id=?",(message.message_id,)).fetchone()
   if existing is None: raise RuntimeError("message disappeared during duplicate check")
   if existing[0]!=raw: raise ValueError("message ID collision: existing ID has different content")
   return False
 def get(self,message_id):
  with self._connect() as db: row=db.execute("SELECT body FROM messages WHERE message_id=?",(message_id,)).fetchone()
  return Message.from_json(row[0]) if row else None
 def pending(self,now=None):
  now=time.time() if now is None else now
  with self._connect() as db: rows=db.execute("SELECT body FROM messages WHERE status IN ('queued','received') ORDER BY received_at ASC").fetchall()
  out=[]
  for (raw,) in rows:
   msg=Message.from_json(raw)
   if msg.expires_at>now and msg.hop_count<msg.max_hops: out.append(msg)
  return out
 def mark(self,message_id,status,error=None):
  if status not in {"queued","received","delivered","expired","rejected"}: raise ValueError("invalid message status")
  with self._connect() as db:
   cur=db.execute("UPDATE messages SET status=?,last_error=? WHERE message_id=?",(status,error,message_id))
   if cur.rowcount==0: raise KeyError("unknown message ID")
 def all_records(self):
  with self._connect() as db: rows=db.execute("SELECT message_id,body,status,received_at,last_error FROM messages ORDER BY received_at DESC").fetchall()
  return [{"message_id":r[0],"message":Message.from_json(r[1]).to_dict(),"status":r[2],"received_at":r[3],"last_error":r[4]} for r in rows]
 def counts(self):
  with self._connect() as db: rows=db.execute("SELECT status,COUNT(*) FROM messages GROUP BY status").fetchall()
  return {k:v for k,v in rows}
