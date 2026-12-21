"""Inspect HetRec tables without loading them into memory."""
from pathlib import Path

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"
TABLES = ("movies", "movie_directors", "movie_actors", "movie_genres",
          "movie_tags", "tags", "user_ratedmovies")


def check(root: Path) -> int:
    failed = False
    for table in TABLES:
        path = root / f"{table}.dat"
        if not path.is_file():
            print(f"{path.name}: missing")
            failed = True
            continue
        with path.open("rb") as stream:
            header = stream.readline().decode("utf-8-sig", errors="replace").strip()
            rows = sum(1 for line in stream if line.strip())
        print(f"{path.name}: {rows} rows | {header}")
        if not header or header.split()[0].isdigit() or not rows:
            print("  Invalid header or empty table")
            failed = True
    return int(failed)


if __name__ == "__main__":
    raise SystemExit(check(RAW))
