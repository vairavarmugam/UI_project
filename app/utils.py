import pandas as pd
from datetime import datetime
from . import models
import json

def import_csv_to_db(db, file_path: str, mapping_file="column_mapping.json"):
    with open(mapping_file, "r") as f:
        mapping = json.load(f)

    df = pd.read_csv(file_path)

    records = []
    for _, row in df.iterrows():
        record = models.PickRecord(
            container_id = str(row.get(mapping["container_id"], "")),
            shipment_number = str(row.get(mapping.get("shipment_number", ""), "")),
            product_name = str(row.get(mapping.get("product_name", ""), "")),
            pick_location = str(row.get(mapping.get("pick_location", ""), "")),
            pick_user = str(row.get(mapping.get("pick_user", ""), "")),
            picked_ts = row.get(mapping.get("picked_ts")) or None,
            title = str(row.get(mapping.get("title", ""), "")),
            other = row.to_dict()
        )
        records.append(record)

    db.bulk_save_objects(records)
    db.commit()

