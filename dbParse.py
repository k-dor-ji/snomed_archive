import sqlite3

#Takes the database file and returns the id and term for further merge with the concept database file
def create_new_database_with_concepts(source_database_path, new_database_path):
    # Connect to the source SQLite database
    conn_source = sqlite3.connect(source_database_path)
    cursor_source = conn_source.cursor()

    # Retrieve concept IDs and terms from the "Description" table
    cursor_source.execute("SELECT conceptId, term FROM Description")
    concepts = cursor_source.fetchall()

    # Close the cursor and connection to the source database
    cursor_source.close()
    conn_source.close()

    # Connect to the new SQLite database
    conn_new = sqlite3.connect(new_database_path)
    cursor_new = conn_new.cursor()

    # Drop any existing unique index on the conceptId column
    cursor_new.execute("DROP INDEX IF EXISTS idx_conceptId")

    # Create a new table in the new database without a unique constraint
    cursor_new.execute('''CREATE TABLE IF NOT EXISTS Concepts (
                            conceptId TEXT,
                            term TEXT
                          )''')

    # Insert retrieved concepts into the new table
    cursor_new.executemany("INSERT INTO Concepts (conceptId, term) VALUES (?, ?)", concepts)

    # Commit changes and close the cursor and connection to the new database
    conn_new.commit()
    cursor_new.close()
    conn_new.close()

    # Return the fetched concepts
    return concepts

# Example usage
database_path = 'db/description.db'
new_db = 'db/new.db'
concepts = create_new_database_with_concepts(database_path, new_db)

# Print the retrieved concept IDs and terms
for concept_id, term in concepts:
    print(f"Concept ID: {concept_id}, Term: {term}")
