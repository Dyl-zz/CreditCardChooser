CREATE TABLE cards (
    id                 INTEGER PRIMARY KEY,
    card_name          TEXT NOT NULL UNIQUE,
    issuer             TEXT NOT NULL,
    annual_fee_cents   INTEGER NOT NULL DEFAULT 0,
    point_value_cents  REAL NOT NULL DEFAULT 1.0
    base_rate_bps      INTEGER NOT NULL DEFAULT 100
);
CREATE TABLE categories (       -- makes ONE table, named table_name
    id                 INTEGER PRIMARY KEY,
    category_name           TEXT NOT NULL UNIQUE
);

CREATE TABLE reward_rules (
    id           INTEGER PRIMARY KEY,
    card_id      INTEGER NOT NULL REFERENCES cards(id),
    category_id  INTEGER NOT NULL REFERENCES categories(id),
    rate_bps     INTEGER NOT NULL,
    UNIQUE (card_id, category_id)
);

CREATE TABLE category_aliases (
    alias_text   TEXT PRIMARY KEY,
    category_id  INTEGER NOT NULL REFERENCES categories(id)
);