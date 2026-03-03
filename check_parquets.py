import os
import pyarrow.parquet as pq

ROOT = "impossible_questions"

def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".parquet"))

    for fname in files:
        path = os.path.join(ROOT, fname)
        print(f"Checking {fname} ...", end="", flush=True)
        try:
            pf = pq.ParquetFile(path)
            rows = pf.metadata.num_rows
            print(f" OK (rows={rows})")
        except Exception as e:
            print(" FAILED")
            print(f"  -> {type(e).__name__}: {e}")

if __name__ == "__main__":
    main()