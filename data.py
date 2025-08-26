import sqlite3
import os
import random

DATABASE = 'locations.db'

def get_db_connection():
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn

def create_table():
    conn = get_db_connection()
    conn.execute(
        """
        CREATE TABLE IF NOT EXISTS locations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            image_path TEXT NOT NULL,
            latitude REAL NOT NULL,
            longitude REAL NOT NULL
        )
        """
    )
    conn.commit()
    conn.close()

def add_location(image_path, latitude, longitude):
    conn = get_db_connection()
    conn.execute(
        "INSERT INTO locations (image_path, latitude, longitude) VALUES (?, ?, ?)",
        (image_path, latitude, longitude)
    )
    conn.commit()
    conn.close()

def add_multiple_locations(locations):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.executemany(
        "INSERT INTO locations (image_path, latitude, longitude) VALUES (?, ?, ?)",
        [(loc['image_path'], loc['latitude'], loc['longitude']) for loc in locations]
    )
    conn.commit()
    conn.close()

def get_random_location():
    conn = get_db_connection()
    cursor = conn.execute("SELECT * FROM locations ORDER BY RANDOM() LIMIT 1")
    location = cursor.fetchone()
    conn.close()
    return location

def get_location_by_id(location_id):
    conn = get_db_connection()
    cursor = conn.execute("SELECT * FROM locations WHERE id = ?", (location_id,))
    location = cursor.fetchone()
    conn.close()
    return location

def initialize_database():
    create_table()
    # The database will be populated by import_locations.py
    # Optionally, you can add a function to clear existing locations here
    # For example:
    # conn = get_db_connection()
    # conn.execute("DELETE FROM locations")
    # conn.commit()
    # conn.close()

def clear_locations():
    conn = get_db_connection()
    # Ensure the table exists before attempting to delete from it
    # Although create_table() is called in initialize_database(),
    # this provides an extra layer of safety if clear_locations() is called independently.
    # create_table()
    conn.execute("DELETE FROM locations")
    conn.commit()
    conn.close()
