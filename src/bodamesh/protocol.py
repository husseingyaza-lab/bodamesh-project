"""Versioned, JSON-serialisable application message envelope."""
from __future__ import annotations
import hashlib,hmac,json,time,uuid
from dataclasses import asdict,dataclass
from typing import Any
PROTOCOL_VERSION=1
@dataclass
class Message:
 message_id:str
 protocol_version:int
 message_type:str
 origin_node:str
 destination:str
 created_at:float
 expires_at:float
 priority:int
 hop_count:int
 max_hops:int
 payload:dict[str,Any]
 schema_version:int=1
 @classmethod
 def create(cls,*,message_type,origin_node,payload,destination="hospital",ttl_seconds=604800,priority=10,max_hops=8):
  now=time.time(); return cls(str(uuid.uuid4()),PROTOCOL_VERSION,message_type,origin_node,destination,now,now+ttl_seconds,priority,0,max_hops,payload)
 def validate(self,now=None):
  now=time.time() if now is None else now
  if self.protocol_version!=PROTOCOL_VERSION: raise ValueError("unsupported protocol version")
  if not self.message_id or not self.origin_node or not self.message_type: raise ValueError("required identity fields missing")
  if self.expires_at<=self.created_at or self.expires_at<=now: raise ValueError("message expired or invalid expiry")
  if self.priority<0 or self.hop_count<0 or self.max_hops<1 or self.hop_count>self.max_hops: raise ValueError("invalid priority or hop limits")
  if not isinstance(self.payload,dict): raise ValueError("payload must be an object")
 def to_dict(self): return asdict(self)
 def to_json(self): return json.dumps(self.to_dict(),separators=(",",":"),sort_keys=True)
 @classmethod
 def from_json(cls,raw):
  data=json.loads(raw)
  if set(data)-set(cls.__dataclass_fields__): raise ValueError("unknown message fields")
  return cls(**data)
def sign_message(message,key):
 """HMAC-SHA256 integrity/authentication only; this does NOT encrypt payloads."""
 return hmac.new(key,message.to_json().encode(),hashlib.sha256).hexdigest()
def verify_message(message,key,signature): return hmac.compare_digest(sign_message(message,key),signature)
