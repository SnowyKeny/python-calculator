import json
from pathlib import Path


def main() -> None:
    config_path = Path("practice5/config/project.json")
    with config_path.open("r", encoding="utf-8") as f:
        data = json.load(f)

    name = data.get("name", "Не указано")
    version = data.get("version", "Не указана")
    features = data.get("features", [])

    print(f"Название проекта: {name}")
    print(f"Версия: {version}")
    print(f"Количество возможностей: {len(features)}")


if __name__ == "__main__":
    main()