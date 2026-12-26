-- SQLite. Matches the INSERTs in the notebook. Money = shillings * 10_000.
PRAGMA foreign_keys = ON;

CREATE TABLE roles (
    role_uuid TEXT PRIMARY KEY,
    role_name TEXT NOT NULL UNIQUE
);

CREATE TABLE members (
    member_uuid  TEXT PRIMARY KEY,
    national_id  TEXT UNIQUE,
    member_name  TEXT NOT NULL,
    phone_number TEXT,
    gender       TEXT
);

CREATE TABLE meetings (
    meeting_uuid  TEXT PRIMARY KEY,
    meeting_index TEXT NOT NULL UNIQUE,
    meeting_name  TEXT NOT NULL,
    meeting_date  TEXT NOT NULL
);

CREATE TABLE attendances (
    attendance_uuid   TEXT PRIMARY KEY,
    member_uuid       TEXT NOT NULL REFERENCES members,
    meeting_uuid      TEXT NOT NULL REFERENCES meetings,
    attendance_status TEXT NOT NULL,
    UNIQUE (member_uuid, meeting_uuid)
);

CREATE TABLE donations (
    donation_uuid          TEXT PRIMARY KEY,
    request_date           TEXT NOT NULL,
    requesting_member_uuid TEXT NOT NULL REFERENCES members,
    donation_name          TEXT NOT NULL
);

CREATE TABLE transactions (
    transaction_uuid   TEXT PRIMARY KEY,
    transaction_type   TEXT NOT NULL CHECK (transaction_type IN ('monthly','benevolence','arrears','fines')),
    amount_transacted  INTEGER NOT NULL CHECK (typeof(amount_transacted) = 'integer'),
    transaction_status TEXT NOT NULL,
    transaction_date   TEXT NOT NULL,
    member_uuid        TEXT NOT NULL REFERENCES members,
    donation_uuid      TEXT REFERENCES donations
);