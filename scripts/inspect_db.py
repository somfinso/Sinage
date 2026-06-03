import sqlite3
import os
import sys

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
DB_PATH = os.path.join(BASE_DIR, 'db.sqlite3')
MEDIA_DIR = os.path.join(BASE_DIR, 'media')

print('BASE_DIR:', BASE_DIR)
print('DB_PATH:', DB_PATH)
print('MEDIA_DIR:', MEDIA_DIR)

if not os.path.exists(DB_PATH):
    print('Database not found at', DB_PATH)
    sys.exit(1)

con = sqlite3.connect(DB_PATH)
cur = con.cursor()
cur.execute("SELECT name FROM sqlite_master WHERE type='table'")
tables = [r[0] for r in cur.fetchall()]
print('Tables:', tables)

# find candidate table containing receipe_image
candidate_tables = [t for t in tables if 'vege' in t.lower() or 'receipe' in t.lower()]
print('Candidate tables:', candidate_tables)

found = None
for t in candidate_tables:
    try:
        cur.execute(f"PRAGMA table_info('{t}')")
        cols = [c[1] for c in cur.fetchall()]
        print(f"Columns for {t}:", cols)
        if 'receipe_image' in cols:
            found = t
            break
    except Exception as e:
        print('Error inspecting table', t, e)

if not found:
    print('No table with column receipe_image found.')
    con.close()
    sys.exit(1)

print('Using table:', found)
cur.execute(f"SELECT id, receipe_name, receipe_image FROM '{found}'")
rows = cur.fetchall()
print('Rows found:', len(rows))
for r in rows:
    id_, name, image = r
    print('ID:', id_, 'Name:', name, 'ImageField:', image)
    if image:
        file_path = os.path.join(MEDIA_DIR, image.replace('/', os.sep))
        print(' -> file exists:', os.path.exists(file_path), 'path:', file_path)

con.close()
