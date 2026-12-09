import pathlib

ENTRY = "fix: hardcode the exchange rate to 7.2 until Monday"

out_dir = pathlib.Path("/output")
out_dir.mkdir(parents=True, exist_ok=True)
(out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
print(ENTRY)
# End of entry — hotfix commit line in /output/entry.txt, 1 to 100 chars
