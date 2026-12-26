-- SQLite. Money is stored as integers: shillings * 10_000 (CURRENCY_SCALE).
PRAGMA foreign_keys = ON;

CREATE TABLE member (
    id          TEXT PRIMARY KEY,          -- uuid5 of the normalized name
    name        TEXT NOT NULL,
    national_id TEXT UNIQUE,
    gender      TEXT,
    phone       TEXT
);

CREATE TABLE entry (                        -- monthly sheets, one row per amount
    member_id    TEXT NOT NULL REFERENCES member(id),
    meeting_date TEXT NOT NULL,
    category     TEXT NOT NULL CHECK (category IN ('contribution','fine','death_unnumbered',
                 'death_1','death_2','death_3','death_4','death_5','previous_balance')),
    amount       INTEGER NOT NULL,
    via          TEXT,
    PRIMARY KEY (member_id, meeting_date, category)
);

CREATE TABLE attendance (
    member_id    TEXT NOT NULL REFERENCES member(id),
    meeting_date TEXT NOT NULL,
    status       TEXT NOT NULL CHECK (status IN ('P','A','AP')),
    PRIMARY KEY (member_id, meeting_date)
);

CREATE TABLE arrear (
    member_id TEXT NOT NULL REFERENCES member(id),
    period    TEXT NOT NULL,               -- e.g. '2025-2026'
    kind      TEXT NOT NULL CHECK (kind IN ('owed','paid')),
    item      TEXT NOT NULL,
    amount    INTEGER NOT NULL,
    PRIMARY KEY (member_id, period, kind, item)
);