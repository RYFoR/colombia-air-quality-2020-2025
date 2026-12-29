#!/usr/bin/env python3
"""Create small, reproducible yearly CSV samples for uploading.

Reads only YYYY.parquet files in yearly/processed, excluding masters.
Writes yearly/shadow/YYYY_shadow.csv using UTF-8 with BOM and semicolons.
All original columns are kept in their original order. Source files are
never changed. Default: 1,000 uniformly sampled rows per year without
replacement, or every row if the file is smaller. Selected rows are written
in source order. The seed and year determine the selection reproducibly
for unchanged inputs. A random sample does not guarantee coverage of every
station, pollutant, unit or month.

Parquet metadata supplies row counts, so the script need not scan all rows
to choose samples. Only row groups containing selected rows are read, in
bounded batches. Sampling may still touch most row groups. Memory use is
bounded by a decoded batch plus the selected row indices.

Dependency: python -m pip install pyarrow
Usage: python create_shadow_samples.py [--samples 1000] [--seed 42]
       [--input-dir PATH] [--output-dir PATH] [--overwrite]
"""

from __future__ import annotations

import argparse
import csv
import os
import random
import re
import tempfile
from bisect import bisect_left
from pathlib import Path


ROOT = Path(__file__).resolve().parent


def sample_year(source: Path, destination: Path, samples: int, seed: int,
                overwrite: bool) -> tuple[int, int]:
    import pyarrow.parquet as pq

    if destination.exists() and not overwrite:
        raise FileExistsError(f"Output exists: {destination}")
    with pq.ParquetFile(source) as parquet:
        total = parquet.metadata.num_rows
        rng = random.Random(f"{seed}:{source.stem}")
        selected = sorted(rng.sample(range(total), min(samples, total)))
        descriptor, temporary_name = tempfile.mkstemp(
            prefix=f".{source.stem}-", suffix=".csv.tmp", dir=destination.parent
        )
        temporary = Path(temporary_name)
        written = 0
        try:
            with os.fdopen(descriptor, "w", encoding="utf-8-sig", newline="") as handle:
                writer = csv.writer(handle, delimiter=";", lineterminator="\n")
                writer.writerow(parquet.schema_arrow.names)
                group_start = 0
                for group in range(parquet.metadata.num_row_groups):
                    group_end = group_start + parquet.metadata.row_group(group).num_rows
                    lower = bisect_left(selected, group_start)
                    upper = bisect_left(selected, group_end, lo=lower)
                    if lower < upper:
                        position = lower
                        batch_start = group_start
                        for batch in parquet.iter_batches(
                            row_groups=[group], batch_size=65_536, use_threads=False
                        ):
                            batch_end = batch_start + batch.num_rows
                            end = bisect_left(selected, batch_end, lo=position, hi=upper)
                            if position < end:
                                indices = [index - batch_start for index in selected[position:end]]
                                # Column-oriented lists avoid dictionary lookups per cell
                                # and preserve the original column order explicitly.
                                columns = [column.take(indices).to_pylist() for column in batch.columns]
                                writer.writerows(zip(*columns))
                                written += end - position
                            position = end
                            batch_start = batch_end
                            if position == upper:
                                break
                    group_start = group_end
                if written != len(selected):
                    raise RuntimeError(f"Expected {len(selected)} samples, wrote {written}: {source}")
            if overwrite:
                os.replace(temporary, destination)
            else:
                os.link(temporary, destination)
        finally:
            temporary.unlink(missing_ok=True)
    return written, total


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--samples", type=int, default=1000, help="Rows per year (default: 1000)")
    parser.add_argument("--seed", type=int, default=42)
    parser.add_argument("--input-dir", type=Path, default=ROOT / "yearly" / "processed")
    parser.add_argument("--output-dir", type=Path, default=ROOT / "yearly" / "sampled")
    parser.add_argument("--overwrite", action="store_true")
    args = parser.parse_args()
    if args.samples < 1:
        parser.error("--samples must be positive")
    input_dir = args.input_dir.resolve()
    if not input_dir.is_dir():
        parser.error(f"Input directory does not exist: {input_dir}")
    sources = sorted(path for path in input_dir.iterdir()
                     if path.is_file() and re.fullmatch(r"[0-9]{4}\.parquet", path.name))
    if not sources:
        parser.error(f"No YYYY.parquet files found in {input_dir}; run csv_to_parquet.py first")
    output_dir = args.output_dir.resolve()
    destinations = [output_dir / f"{source.stem}_sample.csv" for source in sources]
    if not args.overwrite:
        for destination in destinations:
            if destination.exists():
                parser.error(f"Output exists: {destination}; use --overwrite")
    try:
        import pyarrow.parquet  # noqa: F401
    except ImportError:
        parser.error("PyArrow is required. Install with: python -m pip install pyarrow")
    output_dir.mkdir(parents=True, exist_ok=True)
    for source, destination in zip(sources, destinations):
        print(f"Sampling {source.name} ...", flush=True)
        count, total = sample_year(source, destination, args.samples, args.seed, args.overwrite)
        print(f"  {destination.name}: {count:,} samples from {total:,} rows", flush=True)
    print(f"Done: {len(sources)} sample CSVs in {output_dir}")


if __name__ == "__main__":
    main()
