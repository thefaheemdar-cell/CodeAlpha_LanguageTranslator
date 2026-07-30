import sqlite3
import os


class Database:

    def __init__(self):

        os.makedirs("database", exist_ok=True)

        self.conn = sqlite3.connect("database/history.db")
        self.cursor = self.conn.cursor()

        self.create_table()

    def create_table(self):

        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS history(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            source_language TEXT,
            target_language TEXT,
            input_text TEXT,
            translated_text TEXT,
            date TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
        """)

        self.conn.commit()

    def save(self, source, target, original, translated):

        self.cursor.execute("""
        INSERT INTO history
        (
            source_language,
            target_language,
            input_text,
            translated_text
        )
        VALUES(?,?,?,?)
        """, (source, target, original, translated))

        self.conn.commit()

    def fetch(self):

        self.cursor.execute("""
            SELECT
                source_language,
                target_language,
                input_text,
                translated_text,
                date
            FROM history
            ORDER BY id DESC
        """)

        rows = self.cursor.fetchall()

        if not rows:
            return "No translation history found."

        output = ""

        for i, row in enumerate(rows, start=1):
            output += (
                f"Translation #{i}\n"
                f"{'=' * 60}\n"
                f"Source Language : {row[0]}\n"
                f"Target Language : {row[1]}\n\n"
                f"Original Text:\n{row[2]}\n\n"
                f"Translated Text:\n{row[3]}\n\n"
                f"Date : {row[4]}\n"
                f"{'-' * 60}\n\n"
            )

        return output
    def search(self, keyword):

        self.cursor.execute("""
        SELECT
        source_language,
        target_language,
        input_text,
        translated_text,
        date
        FROM history
        WHERE
        input_text LIKE ?
        OR translated_text LIKE ?
        ORDER BY id DESC
        """, (f"%{keyword}%", f"%{keyword}%"))

        rows = self.cursor.fetchall()

        return rows

    def delete_all(self):

        self.cursor.execute("DELETE FROM history")

        self.conn.commit()

    def total_records(self):

        self.cursor.execute("SELECT COUNT(*) FROM history")

        return self.cursor.fetchone()[0]

    def last_translation(self):

        self.cursor.execute("""
        SELECT translated_text
        FROM history
        ORDER BY id DESC
        LIMIT 1
        """)

        row = self.cursor.fetchone()

        if row:
            return row[0]

        return ""

    def close(self):

        self.conn.close()