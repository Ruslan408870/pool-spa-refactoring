from pathlib import Path

SOURCE = Path("hooks/pre-commit")
TARGET = Path(".git/hooks/pre-commit")

text = SOURCE.read_text(encoding="utf-8").replace("\r\n", "\n")
TARGET.write_bytes(text.encode("utf-8"))
TARGET.chmod(0o755)
print("pre-commit хук установлен")
