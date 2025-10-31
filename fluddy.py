import csv
import hashlib


def md5(file_name):
    hash_md5 = hashlib.md5()
    with file_name as f:
        for chunk in iter(lambda: f.read(4096), b""):
            hash_md5.update(chunk)
    return hash_md5.hexdigest()


def read_csv(path):
    rows = []
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for i, r in enumerate(reader, start=1):
            _id = int(r["id"])
            _hash = (r.get("hash") or "").strip()
            _type = (r.get("type") or "").strip()
            rows.append({"id": _id, "hash": _hash, "type": _type})
    return rows


def main():
    _data = read_csv("hashes.csv")
    _hash = md5(open("mod.jar", "rb"))
    print(f"Hash: {_hash}")
    print(f'Result: {[item for item in _data if item['hash'].lower() == _hash]}')


if __name__ == "__main__":
    main()
