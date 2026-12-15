import requests
import ipdb

BASE = "http://127.0.0.1:8000"
ipdb.set_trace()
def main() -> None:
    print("Health:", requests.get(f"{BASE}/health", timeout=10).json())

    inbound_payload = {
        "call_sid": "CALL-001",
        "from_number": "+15551234567",
        "to_number": "+15557654321",
        "tenant_name": "Default Tenant"
    }
    print("Inbound:", requests.post(f"{BASE}/calls/inbound", json=inbound_payload, timeout=10).json())

    handle_payload = {
        "call_sid": "CALL-001",
        "caller_text": "I need to know your business hours.",
        "tenant_name": "Default Tenant"
    }
    print("Handle:", requests.post(f"{BASE}/calls/handle", json=handle_payload, timeout=10).json())

if __name__ == "__main__":
    main()
