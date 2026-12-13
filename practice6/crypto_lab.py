import base64
import hashlib
from pathlib import Path


def run_base64_experiment() -> None:
    original = "Учебный проект"
    encoded = base64.b64encode(original.encode("utf-8")).decode("ascii")
    decoded = base64.b64decode(encoded.encode("ascii")).decode("utf-8")

    print("=== Эксперимент А: Base64 ===")
    print(f"Исходная строка: {original}")
    print(f"Base64:          {encoded}")
    print(f"Восстановлено:   {decoded}")


def run_sha256_experiment() -> None:
    file_path = Path("practice6/example.txt")
    file_path.write_text("Учебный тестовый файл для проверки целостности.\n", encoding="utf-8")
    hash_before = hashlib.sha256(file_path.read_bytes()).hexdigest()

    # Меняем ровно один символ в тексте
    file_path.write_text("Учебный тестовый файл для проверки целостности!\n", encoding="utf-8")
    hash_after = hashlib.sha256(file_path.read_bytes()).hexdigest()

    print("\n=== Эксперимент Б: SHA-256 ===")
    print(f"SHA-256 до изменения:    {hash_before}")
    print(f"SHA-256 после изменения: {hash_after}")
    print(f"Хеши совпали:            {hash_before == hash_after}")


def main() -> None:
    run_base64_experiment()
    run_sha256_experiment()


if __name__ == "__main__":
    main()