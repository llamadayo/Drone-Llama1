import sys
import time
import os

import firebase_admin
from firebase_admin import credentials
from firebase_admin import firestore

PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

from drone_llama.config import get_firebase_credentials_path
from drone_llama.flight_control import connect_vehicle
from drone_llama.telemetry import changed_fields, vehicle_snapshot


def init_firestore():
    cred = credentials.Certificate(get_firebase_credentials_path())
    firebase_admin.initialize_app(cred)
    return firestore.client()


def publish_dashboard(collection="QUAD", document="H380-Pi", iterations=100, interval=1):
    db = init_firestore()
    vehicle = connect_vehicle()
    try:
        doc_ref = db.collection(collection).document(document)

        previous_doc = vehicle_snapshot(vehicle)
        doc_ref.set(previous_doc)

        for _ in range(iterations):
            current_doc = vehicle_snapshot(vehicle)
            update_doc = changed_fields(previous_doc, current_doc)
            if update_doc:
                doc_ref.update(update_doc)
            previous_doc = current_doc
            time.sleep(interval)
    finally:
        vehicle.close()

    print("Completed")


def main():
    publish_dashboard()


if __name__ == "__main__":
    main()
