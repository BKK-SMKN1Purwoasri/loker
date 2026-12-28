import json
import os
import urllib.request
from datetime import datetime

API_URL = os.environ.get("GAS_API_URL")
OUTPUT_PATH = "data/loker.json"

def main():
    if not API_URL:
        raise ValueError("Environment variable GAS_API_URL belum diatur!")

    url = f"{API_URL}?action=get_loker"
    req = urllib.request.Request(url, headers={"User-Agent": "BKK-Sync-Bot"})

    print(f"Mengambil data dari: {url}")
    with urllib.request.urlopen(req, timeout=30) as response:
        payload = json.loads(response.read().decode("utf-8"))

    if not payload.get("success"):
        raise RuntimeError(f"API mengembalikan error: {payload}")

    loker_list = payload.get("data", [])

    # Urutkan atau tambahkan metadata waktu pembaruan terakhir
    result = {
        "last_updated": datetime.utcnow().strftime("%Y-%m-%d %H:%M UTC"),
        "total": len(loker_list),
        "data": loker_list
    }

    # Pastikan folder data/ sudah ada
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)

    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=2)

    print(f"Berhasil menyimpan {len(loker_list)} loker aktif ke {OUTPUT_PATH}")

if __name__ == "__main__":
    main()
