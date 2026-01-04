import os
import sqlite3
import fnmatch

def find_sqlite_files(drive='C:\\'):
    """Find all SQLite database files (*.sqlite, *.db) on the specified drive."""
    sqlite_files = []
    for root, _, files in os.walk(drive):
        for file in fnmatch.filter(files, '*.sqlite') + fnmatch.filter(files, '*.db'):
            sqlite_files.append(os.path.join(root, file))
    return sqlite_files

def compact_sqlite_db(db_file):
    """Compact a SQLite database using VACUUM."""
    try:
        conn = sqlite3.connect(db_file)
        conn.execute("VACUUM")
        conn.commit()
        conn.close()
        print(f"Successfully compacted: {db_file}")
    except sqlite3.Error as e:
        print(f"Error compacting {db_file}: {e}")
    except Exception as e:
        print(f"Unexpected error for {db_file}: {e}")

def main():
    print("Searching for SQLite database files on C: drive...")
    sqlite_files = find_sqlite_files()
    
    if not sqlite_files:
        print("No SQLite database files (*.sqlite, *.db) found on C: drive.")
        return

    print(f"Found {len(sqlite_files)} SQLite database files. Starting compaction...")
    for db_file in sqlite_files:
        compact_sqlite_db(db_file)

if __name__ == "__main__":
    main()