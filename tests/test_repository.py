import os
from typing import Any
import psycopg
import pytest

from repository import create_task, get_task, init_schema

pytestmark = pytest.mark.integration


@pytest.fixture
def conn():
    dsn = os.environ["TASKFLOW_TEST_DSN"]

    with psycopg.connect(dsn) as connection:
        init_schema(connection)
        try:
            yield connection
        finally:
            connection.rollback()


def test_create_and_read(conn: Any):
    task_id = create_task(conn, " Audit ")
    assert get_task(conn, task_id) == "Audit"


def test_invalid_title_not_persisted(conn: Any):
    before = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    with pytest.raises(ValueError):
        create_task(conn, "   ")

    after = conn.execute(
        "SELECT COUNT(*) FROM tasks"
    ).fetchone()[0]

    assert before == after