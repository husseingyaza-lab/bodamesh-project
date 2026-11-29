"""Logical clinic -> boda -> hospital software demonstration."""
import argparse,json,tempfile
from pathlib import Path
from .nodes import ClinicNode,MotorcycleNode,HospitalNode
from .store import MessageStore
def run_demo(db_dir=None):
 temp=tempfile.TemporaryDirectory() if db_dir is None else None
 root=Path(db_dir or temp.name); root.mkdir(parents=True,exist_ok=True)
 clinic=ClinicNode("clinic-001",MessageStore(root/"clinic.sqlite3")); boda=MotorcycleNode("boda-001",MessageStore(root/"boda.sqlite3")); hospital=HospitalNode("hospital-001",MessageStore(root/"hospital.sqlite3"))
 msg=clinic.create_stock_report("HF-SYNTHETIC-001",[{"item_code":"ORS-001","quantity":18,"unit":"packs"}],"Synthetic workshop data only. Illustrative reorder threshold: 25 packs. Illustrative request: 40 packs.")
 collected=boda.collect(clinic); delivered=boda.deliver_to(hospital)
 result={"message_id":msg.message_id,"clinic_to_motorcycle":collected,"motorcycle_to_hospital":delivered,"hospital_records":len(hospital.store.all_records()),"hospital_status_counts":hospital.store.counts(),"demo_data":True,"note":"Synthetic stock data; logical software transfer only, no radio transmission."}
 if temp: temp.cleanup()
 return result
def main():
 p=argparse.ArgumentParser(); p.add_argument("--db-dir"); a=p.parse_args(); print(json.dumps(run_demo(a.db_dir),indent=2))
if __name__=="__main__": main()
