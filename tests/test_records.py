import pandas as pd

from app_model.db import connect_database
from app_model.records import RecordStore
from app_model.schema import create_user_table
from app_model.users import login_user, register_user


def make_records(tmp_path):
    """Create a temporary database with two records."""
    conn = connect_database(tmp_path / "test.db")
    df = pd.DataFrame({"country": ["India", "Nepal"]})
    df.to_sql("records", conn, index=False)
    return conn


def make_users(tmp_path):
    """Create a temporary database with an empty users table."""
    conn = connect_database(tmp_path / "test.db")
    create_user_table(conn)
    return conn


def test_count(tmp_path):
    conn = make_records(tmp_path)
    assert RecordStore(conn).count() == 2
    conn.close()


def test_get_all(tmp_path):
    conn = make_records(tmp_path)
    df = RecordStore(conn).get_all()
    assert list(df.columns) == ["row_id", "country"]
    assert len(df) == 2
    conn.close()


def test_short_password(tmp_path):
    conn = make_users(tmp_path)
    ok, message = register_user(conn, "asha", "abc")
    assert ok is False
    assert message == "Password must be at least 8 characters."
    conn.close()


def test_duplicate_username(tmp_path):
    conn = make_users(tmp_path)
    register_user(conn, "asha", "password123")
    ok, message = register_user(conn, "ASHA", "password456")
    assert ok is False
    assert message == "That username is already taken."
    conn.close()


def test_wrong_password(tmp_path):
    conn = make_users(tmp_path)
    register_user(conn, "asha", "password123")
    ok, message = login_user(conn, "asha", "wrongpass")
    assert ok is False
    conn.close()