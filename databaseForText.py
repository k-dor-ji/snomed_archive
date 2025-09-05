import os
import sqlite3
import shutil

def create_table(conn):
    try:
        cursor = conn.cursor()
        cursor.execute('''CREATE TABLE IF NOT EXISTS lines (line TEXT)''')
        conn.commit()
    except Exception as e:
        print("Error creating table:", e)

def insert_lines(conn, lines):
    try:
        cursor = conn.cursor()
        cursor.executemany("INSERT INTO lines (line) VALUES (?)", [(line,) for line in lines])
        conn.commit()
        print("Lines inserted successfully.")
    except Exception as e:
        print("Error inserting lines:", e)

def move_file(source_path, dest_path):
    try:
        shutil.move(source_path, dest_path)
        print("File moved successfully.")
    except Exception as e:
        print("Error moving file:", e)

def process_files_in_directory(input_directory, output_directory):
    try:
        # Connect to SQLite database
        conn = sqlite3.connect('lines.db')
        create_table(conn)

        # Iterate through files in directory
        for filename in os.listdir(input_directory):
            file_path = os.path.join(input_directory, filename)
            if os.path.isfile(file_path):
                with open(file_path, 'r', encoding='utf-8') as file:
                    lines = file.readlines()
                    insert_lines(conn, lines)
                
                # Move the processed file to the output directory
                move_file(file_path, os.path.join(output_directory, filename))

        conn.close()
        print("All files processed and lines stored in the database.")
    except Exception as e:
        print("Error processing files:", e)

# Usage example
input_directory = 'extracted'
output_directory = 'answer'
process_files_in_directory(input_directory, output_directory)
