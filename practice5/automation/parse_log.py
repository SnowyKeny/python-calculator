from collections import Counter
from pathlib import Path
import sys


def analyze_log(log_path: Path) -> Counter:
    """Считывает лог-файл и подсчитывает количество строк по уровням INFO, WARNING, ERROR."""
    if not log_path.exists():
        raise FileNotFoundError(f"Файл лога не найден: {log_path}")
    if not log_path.is_file():
        raise IsADirectoryError(f"Указанный путь не является файлом: {log_path}")

    counts: Counter[str] = Counter()
    with log_path.open("r", encoding="utf-8") as file:
        for line in file:
            upper_line = line.upper()
            for level in ("INFO", "WARNING", "ERROR"):
                if level in upper_line:
                    counts[level] += 1
                    break
    return counts


def main() -> int:
    target = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("practice5/automation/app.log")
    try:
        counts = analyze_log(target)
    except (OSError, UnicodeDecodeError) as exc:
        print(f"Ошибка при обработке лога: {exc}", file=sys.stderr)
        return 1

    print(f"Файл: {target}")
    print(f"INFO: {counts['INFO']}")
    print(f"WARNING: {counts['WARNING']}")
    print(f"ERROR: {counts['ERROR']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())