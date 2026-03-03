import os
import re
import pandas as pd
import pyarrow.parquet as pq

# 你的 parquet 資料夾路徑（如果你有 symlink 就是這個）
ROOT = "impossible_questions"

# 輸出檔名
CSV_OUT = "impossible_stats.csv"
MD_OUT = "impossible_stats.md"


def parse_filename(fname: str):
    """
    嘗試從檔名拆出 domain / source / 宣稱的樣本數 (from filename)。
    例如:
      math__combined_118.2k.part1.parquet
      logic__reasoning_gym_40.6k.parquet
    """
    base = fname.replace(".parquet", "")

    # split domain__rest
    if "__" in base:
        domain, rest = base.split("__", 1)
    else:
        domain, rest = "unknown", base

    # 抓出像 118.2k, 40.6k 這種 pattern
    m = re.search(r"_(\d+(\.\d+)?k)", rest)
    est_from_name = m.group(1) if m else ""

    return domain, rest, est_from_name


def main():
    files = [f for f in os.listdir(ROOT) if f.endswith(".parquet")]
    files = sorted(files)

    rows = []
    for fname in files:
        path = os.path.join(ROOT, fname)
        try:
            pf = pq.ParquetFile(path)
            num_rows = pf.metadata.num_rows
            cols = [name for name in pf.schema.names]
        except Exception as e:
            print(f"[WARN] Failed to read metadata for {fname}: {e}")
            # fallback: 用 pandas 讀頭幾列
            try:
                df_head = pd.read_parquet(path)
                num_rows = len(df_head)
                cols = list(df_head.columns)
            except Exception as e2:
                print(f"[ERROR] Completely failed to read {fname}: {e2}")
                num_rows = None
                cols = []

        domain, rest, est_from_name = parse_filename(fname)

        rows.append(
            {
                "domain": domain,
                "file": fname,
                "rows_in_metadata": num_rows,
                "cols_count": len(cols),
                # 只保留前幾個欄位名字，避免太長
                "cols_preview": ", ".join(cols[:6]),
                "size_hint_from_name": est_from_name,  # e.g. "118.2k"
            }
        )

    df = pd.DataFrame(rows)

    # 根據 domain + rows 排序，方便看
    df = df.sort_values(["domain", "rows_in_metadata", "file"], ascending=[True, False, True])

    # 存成 CSV
    df.to_csv(CSV_OUT, index=False)
    print(f"✅ Wrote summary CSV to: {CSV_OUT}")

    # 存成 Markdown 表格（方便在 markdown viewer / GitHub / VSCode 看）
    try:
        md_table = df.to_markdown(index=False)
    except Exception:
        # 某些 pandas 沒有 to_markdown，就簡單輸出
        md_table = df.to_string(index=False)

    with open(MD_OUT, "w", encoding="utf-8") as f:
        f.write("# Impossible Questions – File Summary\n\n")
        f.write(md_table)
        f.write("\n")

    print(f"✅ Wrote summary Markdown to: {MD_OUT}")

    # 終端機只印一點點預覽，不炸掉螢幕
    print("\nPreview:")
    print(df.head(10).to_string(index=False))


if __name__ == "__main__":
    main()