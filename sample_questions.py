import os
from textwrap import shorten

import pyarrow.parquet as pq
import pandas as pd

ROOT = "impossible_questions"
OUT = "sampled_questions.md"
SAMPLES_PER_FILE = 5

CANDIDATE_Q_COLS = [
    "prompt",
    "question",
    "instruction",
    "inputs",
    "query",
    "problem",
    "input",
    "text",
]


def detect_qcol(cols):
    # 根據常見欄位名猜題目欄位
    for c in CANDIDATE_Q_COLS:
        if c in cols:
            return c
    # fallback: 第一個欄位
    return cols[0] if cols else None


def sample_from_file(path, fname):
    """嘗試從一個 parquet 檔裡撈一些 rows 出來，壞掉的 row group 直接跳過。"""
    try:
        pf = pq.ParquetFile(path)
    except Exception as e:
        print(f"  [SKIP] Cannot open ParquetFile for {fname}: {e}")
        return None, None, None

    cols = pf.schema.names
    qcol = detect_qcol(cols)
    if qcol is None:
        print(f"  [SKIP] No columns found in {fname}")
        return None, None, None

    num_row_groups = pf.num_row_groups
    print(f"  num_row_groups = {num_row_groups}, qcol = {qcol}")

    dfs = []
    for rg in range(num_row_groups):
        try:
            # 只讀題目欄位，減少 memory / 壞點的機率
            table = pf.read_row_group(rg, columns=[qcol])
            df_rg = table.to_pandas()
            if not df_rg.empty:
                dfs.append(df_rg)
        except Exception as e:
            print(f"    [SKIP RG {rg}] {type(e).__name__}: {e}")
            continue

        # 如果累積到某個數量就夠用了
        total_rows = sum(len(d) for d in dfs)
        if total_rows >= SAMPLES_PER_FILE * 3:
            break

    if not dfs:
        print(f"  [SKIP] No usable row groups in {fname}")
        return None, None, None

    df_all = pd.concat(dfs, ignore_index=True)
    return df_all, qcol, len(df_all)


def main():
    files = sorted(f for f in os.listdir(ROOT) if f.endswith(".parquet"))

    lines = ["# Sampled Impossible Questions (row-group robust)\n"]

    for fname in files:
        path = os.path.join(ROOT, fname)
        print(f"\nSampling from {fname}...")

        df, qcol, total_rows = sample_from_file(path, fname)
        if df is None or qcol is None:
            continue

        n = min(SAMPLES_PER_FILE, len(df))
        sampled = df.sample(n=n, random_state=42)

        lines.append(f"\n## File: `{fname}`  (usable_rows={total_rows})\n")
        lines.append(f"- Detected question column: `{qcol}`\n")

        for i, (_, row) in enumerate(sampled.iterrows(), start=1):
            q = str(row[qcol]).replace("\n", " ")
            q = shorten(q, width=500, placeholder=" ...")
            lines.append(f"\n### Example {i}\n")
            lines.append("```text")
            lines.append(q)
            lines.append("```")

    with open(OUT, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))

    print(f"\n✅ Wrote: {OUT}")


if __name__ == "__main__":
    main()