import sqlite3


def main() -> None:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()

    cursor.execute("CREATE TABLE users (id INTEGER PRIMARY KEY, name TEXT)")
    cursor.executemany(
        "INSERT INTO users (name) VALUES (?)",
        [("alice",), ("bob",)],
    )
    conn.commit()

    for probe in ["alice", "unknown", "' OR '1'='1"]:
        cursor.execute("SELECT name FROM users WHERE name = ?", (probe,))
        rows = cursor.fetchall()
        print(f"Поиск {probe!r} -> найдено: {rows}")

    conn.close()


if __name__ == "__main__":
    main()
