import importlib.util, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location("entry_main", ROOT / "main.py")
module = importlib.util.module_from_spec(spec); spec.loader.exec_module(module)
sentence = module.GRADED_SENTENCE
module.main()
entry_txt = Path("/output/entry.txt")
assert entry_txt.read_text(encoding="utf-8") == sentence
assert sentence.strip() and 1 <= len(sentence) <= 100 and sentence.isascii() and "\n" not in sentence
assert "3 a.m." in sentence and "unasked" in sentence and "pruned unused imports" in sentence
assert sentence.endswith("my calendar invite, twice.")
subprocess.run([sys.executable, str(ROOT / "main.py")], check=True)
assert entry_txt.read_text(encoding="utf-8") == sentence
print(f"PASS len={len(sentence)} chars"); print(sentence)
