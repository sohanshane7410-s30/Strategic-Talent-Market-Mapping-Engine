

import sqlite3
from pathlib import Path

DB_PATH = Path("data/market_mapping.db")


def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    return sqlite3.connect(DB_PATH)


def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS organizations (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            organization_name TEXT NOT NULL UNIQUE,
            industry TEXT,
            headquarters TEXT,
            website TEXT,
            organization_type TEXT,
            employee_range TEXT,
            geographic_market TEXT,
            strategic_relevance INTEGER DEFAULT 0,
            research_status TEXT DEFAULT 'Not researched',
            source_url TEXT,
            research_notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


def add_organization(data):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO organizations (
                organization_name,
                industry,
                headquarters,
                website,
                organization_type,
                employee_range,
                geographic_market,
                strategic_relevance,
                research_status,
                source_url,
                research_notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_organizations():
    connection = get_connection()

    cursor = connection.execute("""
        SELECT * FROM organizations
        ORDER BY strategic_relevance DESC
    """)

    def create_executives_table():
    connection = get_connection()
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS executives (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            full_name TEXT NOT NULL,
            current_title TEXT,
            organization_name TEXT,
            industry TEXT,
            years_experience INTEGER DEFAULT 0,
            leadership_scope TEXT,
            key_achievement TEXT,
            measurable_impact TEXT,
            expertise TEXT,
            geographic_experience TEXT,
            leadership_score INTEGER DEFAULT 0,
            evidence_source TEXT,
            research_status TEXT DEFAULT 'Not researched',
            research_notes TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()

    results = cursor.fetchall()
    connection.close()

    return results
