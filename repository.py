from task import validate_title


def init_schema(conn):
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
            title TEXT NOT NULL
        )
        """
    )


def create_task(conn, title: str) -> int:
    row = conn.execute(
        "INSERT INTO tasks (title) VALUES (%s) RETURNING id",
        (validate_title(title),),
    ).fetchone()
    return row[0]


def get_task(conn, task_id: int):
    row = conn.execute(
        "SELECT title FROM tasks WHERE id = %s", (task_id,)
    ).fetchone()
    return row[0] if row else None
