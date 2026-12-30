import json, sys

CATEGORIES = {"apk_berbahaya", "phishing_akun", "hadiah_palsu", "lowongan_palsu",
              "penyamaran", "investasi_bodong", "toko_palsu", "lainnya", "normal"}
RISKS = {"rendah", "sedang", "tinggi"}
FIELDS = {"id", "text", "is_scam", "risk", "category", "red_flags", "source"}

def check(path):
    errors, ids, total = [], set(), 0
    with open(path, encoding="utf-8") as f:
        for n, line in enumerate(f, 1):
            if not line.strip():
                continue
            total += 1
            try:
                d = json.loads(line)
                assert set(d) == FIELDS, "field kurang/lebih"
                assert d["id"] not in ids, "id dobel"
                assert isinstance(d["is_scam"], bool), "is_scam harus true/false"
                assert d["risk"] in RISKS, "risk tidak dikenal"
                assert d["category"] in CATEGORIES, "category tidak dikenal"
                assert d["is_scam"] == (d["category"] != "normal"), "is_scam tidak cocok dengan category"
                assert isinstance(d["red_flags"], list), "red_flags harus list"
                assert d["source"] in {"sintetis", "asli"}, "source tidak dikenal"
                ids.add(d["id"])
            except Exception as e:
                errors.append(f"baris {n}: {e}")
    return total, errors

if __name__ == "__main__":
    total, errors = check(sys.argv[1])
    print("\n".join(errors) or f"OK: {total} data valid")
    sys.exit(1 if errors else 0)
