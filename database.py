
import sqlite3
from pathlib import Path

DB_PATH = Path("data/market_mapping.db")


# ==========================================
# DATABASE CONNECTION
# ==========================================

def get_connection():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


# ==========================================
# INITIALIZE ALL DATABASE TABLES
# ==========================================

def initialize_database():
    connection = get_connection()
    cursor = connection.cursor()

    # Organization Intelligence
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

    # Executive Discovery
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


# ==========================================
# ORGANIZATION FUNCTIONS
# ==========================================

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

    try:
        cursor = connection.execute("""
            SELECT * FROM organizations
            ORDER BY strategic_relevance DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


# ==========================================
# EXECUTIVE FUNCTIONS
# ==========================================

def add_executive(data):
    connection = get_connection()

    try:
        connection.execute("""
            INSERT INTO executives (
                full_name,
                current_title,
                organization_name,
                industry,
                years_experience,
                leadership_scope,
                key_achievement,
                measurable_impact,
                expertise,
                geographic_experience,
                leadership_score,
                evidence_source,
                research_status,
                research_notes
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, data)

        connection.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        connection.close()


def get_executives():
    connection = get_connection()

    try:
        cursor = connection.execute("""
            SELECT * FROM executives
            ORDER BY leadership_score DESC
        """)

        return cursor.fetchall()

    finally:
        connection.close()


def delete_executive(executive_id):
    connection = get_connection()

    try:
        connection.execute(
            "DELETE FROM executives WHERE id = ?",
            (executive_id,)
        )

        connection.commit()

    finally:
        connection.close()
