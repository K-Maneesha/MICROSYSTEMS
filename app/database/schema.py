
CREATE_TABLES = """
CREATE TABLE IF NOT EXISTS users (
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    username TEXT UNIQUE NOT NULL,
    password TEXT NOT NULL,
    role TEXT NOT NULL,
    bdm_code TEXT,
    is_active INTEGER DEFAULT 1
);

CREATE TABLE IF NOT EXISTS visits (
    visit_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bdm_code TEXT NOT NULL,
    outlet_code TEXT NOT NULL,
    visit_date TEXT NOT NULL,
    check_in TEXT,
    check_out TEXT,
    duration_minutes INTEGER,
    gps_verified INTEGER DEFAULT 0,
    gps_accuracy REAL,
    gps_distance REAL,
    discussion TEXT,
    blockers TEXT,
    payment_collected REAL DEFAULT 0,
    next_order TEXT,
    status TEXT DEFAULT 'Planned',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS visit_checklist (
    checklist_id INTEGER PRIMARY KEY AUTOINCREMENT,
    visit_id INTEGER NOT NULL,
    item TEXT NOT NULL,
    is_completed INTEGER DEFAULT 0,
    FOREIGN KEY (visit_id) REFERENCES visits(visit_id)
);

CREATE TABLE IF NOT EXISTS visit_actions (
    action_id INTEGER PRIMARY KEY AUTOINCREMENT,
    visit_id INTEGER NOT NULL,
    action_description TEXT NOT NULL,
    assigned_to TEXT,
    due_date TEXT,
    status TEXT DEFAULT 'Pending',
    created_at TEXT DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (visit_id) REFERENCES visits(visit_id)
);

CREATE TABLE IF NOT EXISTS beat_plans (
    plan_id INTEGER PRIMARY KEY AUTOINCREMENT,
    bdm_code TEXT NOT NULL,
    outlet_code TEXT NOT NULL,
    planned_date TEXT NOT NULL,
    sequence_number INTEGER,
    status TEXT DEFAULT 'Planned'
);
"""
