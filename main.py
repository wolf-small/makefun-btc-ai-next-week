import os

ENTRY = "Next week Bitcoin will hit $150k because an AI agent misreads 'buy the dip' as a grocery list and panic-buys 4,000 BTC with oat milk."

assert 1 <= len(ENTRY) <= 280
assert ENTRY.strip() == ENTRY and ENTRY.count(".") == 1 and ENTRY.endswith(".")

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
