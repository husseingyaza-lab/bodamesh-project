import tempfile,unittest,time
from pathlib import Path
from bodamesh.protocol import Message,sign_message,verify_message
from bodamesh.store import MessageStore
from bodamesh.nodes import ClinicNode,MotorcycleNode,HospitalNode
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
 def test_negative_quantity(self):
  with self.assertRaises(ValueError): self.clinic.create_stock_report("HF-01",[{"item_code":"X","quantity":-1}])
if __name__=="__main__": unittest.main()
