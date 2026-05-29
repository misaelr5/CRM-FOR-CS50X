import csv
import json
import os
from datetime import datetime
from uuid import uuid4

from werkzeug.utils import secure_filename


def save_import_file(upload, import_folder):
    filename = secure_filename(upload.filename or "")
    extension = os.path.splitext(filename.lower())[1]
    if not filename or extension not in {".csv", ".json"}:
        return None, "Upload a valid .csv or .json file."

    os.makedirs(import_folder, exist_ok=True)
    timestamp = datetime.now().strftime("%Y%m%d%H%M%S")
    safe_name = f"{timestamp}-{uuid4().hex[:8]}-{filename}"
    destination = os.path.join(import_folder, safe_name)
    upload.save(destination)
    return destination, None


def parse_import_file(path):
    extension = os.path.splitext(path.lower())[1]
    if extension == ".csv":
        with open(path, newline="", encoding="utf-8-sig") as csv_file:
            return list(csv.DictReader(csv_file))
    with open(path, encoding="utf-8-sig") as json_file:
        payload = json.load(json_file)
    if isinstance(payload, dict):
        for key in ("responses", "rows", "data", "leads", "clients"):
            if isinstance(payload.get(key), list):
                payload = payload[key]
                break
    if not isinstance(payload, list) or any(not isinstance(item, dict) for item in payload):
        raise ValueError("JSON must be an array of objects or contain a responses/rows/data list.")
    return payload
