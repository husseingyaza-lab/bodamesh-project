import tempfile,unittest,time
from pathlib import Path
from bodamesh.protocol import Message,sign_message,verify_message
from bodamesh.store import MessageStore
from bodamesh.nodes import ClinicNode,MotorcycleNode,HospitalNode
from bodamesh.dashboard import ingest_message
class BodaMeshTests(unittest.TestCase):
 def setUp(self):
  self.tmp=tempfile.TemporaryDirectory(); p=Path(self.tmp.name); self.clinic=ClinicNode("clinic-a",MessageStore(p/"c.db")); self.boda=MotorcycleNode("boda-a",MessageStore(p/"b.db")); self.hospital=HospitalNode("hospital",MessageStore(p/"h.db"))
 def tearDown(self): self.tmp.cleanup()
 def test_end_to_end(self):
  m=self.clinic.create_stock_report("HF-01",[{"item_code":"ITEM-1","quantity":4}]); self.assertEqual(self.boda.collect(self.clinic),1); self.assertEqual(self.boda.deliver_to(self.hospital),1); self.assertEqual(self.hospital.store.get(m.message_id).payload["facility_id"],"HF-01")
 def test_duplicate_rejected(self):
  m=self.clinic.create_stock_report("HF-01",[{"item_code":"ITEM-1","quantity":4}]); self.assertTrue(self.hospital.receive(m)); self.assertFalse(self.hospital.receive(m))
 def test_expiry(self):
  m=Message.create(message_type="stock_report",origin_node="c",payload={},ttl_seconds=1)
  with self.assertRaises(ValueError): m.validate(now=time.time()+2)
 def test_hop_limit(self):
  m=Message.create(message_type="stock_report",origin_node="c",payload={},max_hops=1); m.hop_count=2
  with self.assertRaises(ValueError): m.validate()
 def test_hmac_integrity(self):
  m=Message.create(message_type="stock_report",origin_node="c",payload={"x":1}); k=b"test-key"; sig=sign_message(m,k); self.assertTrue(verify_message(m,k,sig)); m.payload["x"]=2; self.assertFalse(verify_message(m,k,sig))
 def test_ingest_ack_after_persist_and_duplicate(self):
  m=self.clinic.create_stock_report("HF-ACK",[{"item_code":"ITEM-2","quantity":7}]); first=ingest_message(m.to_json(),self.hospital.store); second=ingest_message(m.to_json(),self.hospital.store)
  self.assertEqual(first["status"],"stored"); self.assertTrue(first["ack"]); self.assertEqual(second["status"],"duplicate"); self.assertEqual(len(self.hospital.store.all_records()),1)
 def test_negative_quantity(self):
  with self.assertRaises(ValueError): self.clinic.create_stock_report("HF-01",[{"item_code":"X","quantity":-1}])
 def test_existing_rider_copy_acknowledges_clinic(self):
  m=self.clinic.create_stock_report("HF-ACK2",[{"item_code":"ITEM-3","quantity":2}])
  self.boda.store.put(m,"received")
  self.assertEqual(self.boda.collect(self.clinic),1)
  self.assertEqual(self.clinic.store.all_records()[0]["status"],"delivered")
  self.assertEqual(self.boda.store.get(m.message_id).hop_count,1)
 def test_existing_hospital_copy_acknowledges_rider(self):
  m=self.clinic.create_stock_report("HF-ACK3",[{"item_code":"ITEM-4","quantity":3}])
  self.boda.store.put(m,"received")
  self.hospital.store.put(m,"received")
  self.assertEqual(self.boda.deliver_to(self.hospital),1)
  self.assertEqual(self.hospital.store.all_records()[0]["status"],"delivered")
  self.assertEqual(self.hospital.store.get(m.message_id).hop_count,1)
  self.assertEqual(self.boda.store.all_records()[0]["status"],"delivered")
 def test_motorcycle_to_motorcycle_relay_acknowledges_durable_copy(self):
  m=self.clinic.create_stock_report("HF-RELAY",[{"item_code":"ITEM-RELAY","quantity":5}])
  self.boda.collect(self.clinic)
  peer=MotorcycleNode("boda-b",MessageStore(Path(self.tmp.name)/"peer.db"))
  self.assertEqual(self.boda.relay_to(peer),1)
  self.assertEqual(self.boda.store.all_records()[0]["status"],"delivered")
  self.assertEqual(peer.store.get(m.message_id).hop_count,2)
 def test_non_finite_quantity_rejected(self):
  for value in (float("nan"),float("inf"),float("-inf")):
   with self.assertRaises(ValueError): self.clinic.create_stock_report("HF-NAN",[{"item_code":"ITEM-NAN","quantity":value}])
 def test_message_id_collision_rejected(self):
  first=self.clinic.create_stock_report("HF-COLLISION",[{"item_code":"ITEM-5","quantity":1}])
  self.hospital.store.put(first,"received")
  altered=Message.from_json(first.to_json())
  altered.payload["items"][0]["quantity"]=99
  with self.assertRaisesRegex(ValueError,"message ID collision"):
   self.hospital.store.put(altered,"received")
if __name__=="__main__": unittest.main()
