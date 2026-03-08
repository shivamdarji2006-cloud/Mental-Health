import sqlite3

conn = sqlite3.connect('instance/mental_health.db')
cursor = conn.cursor()

# Get current columns
cursor.execute('PRAGMA table_info(assessments)')
cols = [row[1] for row in cursor.fetchall()]
print(f"Current columns: {len(cols)}")

# Add new columns
new_cols = [
    ('q10_anxiety', 'INTEGER DEFAULT 0'),
    ('q11_worry', 'INTEGER DEFAULT 0'),
    ('q12_worry_excess', 'INTEGER DEFAULT 0'),
    ('q13_relax', 'INTEGER DEFAULT 0'),
    ('q14_restless', 'INTEGER DEFAULT 0'),
    ('q15_afraid', 'INTEGER DEFAULT 0'),
    ('q16_health_anxiety', 'INTEGER DEFAULT 0'),
    ('q17_stressed', 'INTEGER DEFAULT 0'),
    ('q18_emotional', 'INTEGER DEFAULT 0'),
    ('q17_mood', 'INTEGER DEFAULT 0'),
    ('q18_energy', 'INTEGER DEFAULT 0'),
    ('q19_social', 'INTEGER DEFAULT 0'),
    ('q20_hopeless', 'INTEGER DEFAULT 0'),
    ('q21_irritable', 'INTEGER DEFAULT 0'),
    ('q22_concentration', 'INTEGER DEFAULT 0'),
    ('q23_sleep_quality', 'INTEGER DEFAULT 0'),
    ('q24_appetite_change', 'INTEGER DEFAULT 0'),
    ('q25_physical', 'INTEGER DEFAULT 0'),
    ('q26_interest', 'INTEGER DEFAULT 0'),
    ('q27_guilt', 'INTEGER DEFAULT 0'),
    ('q28_selfesteem', 'INTEGER DEFAULT 0'),
    ('q29_racing_heart', 'INTEGER DEFAULT 0'),
    ('q30_breathing', 'INTEGER DEFAULT 0'),
]

for col_name, col_type in new_cols:
    if col_name not in cols:
        try:
            cursor.execute(f'ALTER TABLE assessments ADD COLUMN {col_name} {col_type}')
            print(f'Added: {col_name}')
        except Exception as e:
            print(f'Error adding {col_name}: {e}')
    else:
        print(f'Already exists: {col_name}')

conn.commit()

# Verify
cursor.execute('PRAGMA table_info(assessments)')
cols = [row[1] for row in cursor.fetchall()]
print(f"\nNew columns: {len(cols)}")
print(cols)

conn.close()
print("\nDone!")
