"""
records.py - Stores and manages the API data in the records table.
"""

import pandas as pd

TABLE = "records"


class RecordStore:
    """Work with the records table through one database connection."""

    def __init__(self, conn):
        self.conn = conn

    def count(self):
        """Return the number of records."""
        cur = self.conn.cursor()
        cur.execute(f"SELECT COUNT(*) FROM {TABLE}")
        return cur.fetchone()[0]

    def get_all(self):
        """Return every record, with its row ID."""
        return pd.read_sql(f"SELECT rowid AS row_id, * FROM {TABLE}", self.conn)


def load_csv(conn, csv_path):
    """Load the CSV into the records table and return the number of rows."""
    df = pd.read_csv(csv_path)
    df.to_sql(TABLE, conn, if_exists="replace", index=False)
    return len(df)


def get_columns(conn):
    """Return the column names in the records table."""
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {TABLE} LIMIT 0")
    return [column[0] for column in cur.description]


def _check_column(conn, column):
    """Check that a column name exists in the table."""
    if column not in get_columns(conn):
        raise ValueError(f"Unknown column: {column}")


def search_records(conn, column, text):
    """Find records where a column contains the given text."""
    _check_column(conn, column)
    sql = f"SELECT rowid AS row_id, * FROM {TABLE} WHERE {column} LIKE ?"
    return pd.read_sql(sql, conn, params=(f"%{text}%",))


def add_record(conn, values):
    """Add one record using a dictionary of column names and values."""
    for column in values:
        _check_column(conn, column)

    names = ", ".join(values)
    marks = ", ".join("?" for _ in values)
    cur = conn.cursor()
    cur.execute(
        f"INSERT INTO {TABLE} ({names}) VALUES ({marks})",
        tuple(values.values())
    )
    conn.commit()


def update_record(conn, row_id, column, value):
    """Change one value in one record."""
    _check_column(conn, column)
    cur = conn.cursor()
    cur.execute(
        f"UPDATE {TABLE} SET {column} = ? WHERE rowid = ?",
        (value, row_id)
    )
    conn.commit()
    return cur.rowcount


def delete_record(conn, row_id):
    """Delete one record by its row ID."""
    cur = conn.cursor()
    cur.execute(f"DELETE FROM {TABLE} WHERE rowid = ?", (row_id,))
    conn.commit()
    return cur.rowcount