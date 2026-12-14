from datetime import datetime, timezone
from pathlib import Path
import polars as pl
import yaml


def load_config(path: str = "config/config.yaml") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def detect_separator(file_path: Path) -> str:
    with open(file_path, "r", encoding="utf-8", errors="replace") as f:
        first_line = f.readline()
    return ";" if first_line.count(";") >= first_line.count(",") else ","


def ingest_folder_to_parquet(raw_dir: str, output_parquet: str, source_tag: str) -> None:
    folder = Path(raw_dir)
    csv_files = sorted(folder.glob("*.csv"))
    if not csv_files:
        raise FileNotFoundError(f"No se encontraron archivos .csv en: {folder}")

    ingested_at = datetime.now(timezone.utc).isoformat()
    frames = []

    for csv_file in csv_files:
        sep = detect_separator(csv_file)
        df_part = pl.read_csv(
            csv_file,
            separator=sep,
            infer_schema=False,  # Bronze conserva todo crudo como texto
            encoding="utf8-lossy",
        ).with_columns([
            pl.lit(csv_file.name).alias("_source_file"),
            pl.lit(ingested_at).alias("_ingested_at"),
            pl.lit(source_tag).alias("_source_tag"),
        ])
        frames.append(df_part)

    df_all = pl.concat(frames, how="diagonal")
    out_path = Path(output_parquet)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    df_all.write_parquet(out_path)
    print(f"[OK] {source_tag}: {len(csv_files)} archivo(s) | {df_all.height:,} filas -> {out_path}")


def main() -> None:
    cfg = load_config()
    print("=== Ejecutando Ingesta Capa Bronze (CSV Locales -> Parquet) ===")
    ingest_folder_to_parquet(cfg["paths"]["festivos_raw_dir"], cfg["outputs"]["festivos_bronze"], "festivos_colombia")
    ingest_folder_to_parquet(cfg["paths"]["incidentes_raw_dir"], cfg["outputs"]["incidentes_bronze"], "incidentes_medata")
    ingest_folder_to_parquet(cfg["paths"]["clima_raw_dir"], cfg["outputs"]["clima_bronze"], "clima_kaggle")
    print("=== Capa Bronze generada con éxito ===")


if __name__ == "__main__":
    main()