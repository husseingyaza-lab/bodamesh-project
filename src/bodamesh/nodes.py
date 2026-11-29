"""Logical clinic, motorcycle and hospital nodes; radio is an adapter boundary."""
from dataclasses import replace
from .protocol import Message
class Node:
 def __init__(self,node_id,store): self.node_id,self.store=node_id,store
 def receive(self,message): message.validate(); return self.store.put(message,"received")
 def outgoing(self): return self.store.pending()
class ClinicNode(Node):
 def create_stock_report(self,facility_id,items,notes=""):
  if not facility_id or not items: raise ValueError("facility_id and at least one item required")
  for item in items:
   if not item.get("item_code") or "quantity" not in item or float(item["quantity"])<0: raise ValueError("each item needs item_code and non-negative quantity")
  msg=Message.create(message_type="stock_report",origin_node=self.node_id,payload={"facility_id":facility_id,"items":items,"notes":notes})
  self.store.put(msg,"queued"); return msg
class MotorcycleNode(Node):
 def collect(self,clinic):
  count=0
  for msg in clinic.outgoing():
   if self.receive(msg): clinic.store.mark(msg.message_id,"delivered"); count+=1
  return count
 def relay_to(self,other):
  count=0
  for msg in self.outgoing():
   if msg.hop_count<msg.max_hops and other.receive(replace(msg,hop_count=msg.hop_count+1)): count+=1
  return count
 def deliver_to(self,hospital):
  count=0
  for msg in self.outgoing():
   if hospital.receive(msg): self.store.mark(msg.message_id,"delivered"); count+=1
  return count
class HospitalNode(Node):
 def receive(self,message):
  message.validate(); inserted=self.store.put(message,"received")
  if inserted: self.store.mark(message.message_id,"delivered")
  return inserted
