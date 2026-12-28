CREATE TABLE institution_profiles (
    institution_id bigint PRIMARY KEY REFERENCES accounts ON DELETE CASCADE,
    address text NOT NULL CHECK (btrim(address) <> ''),
    contact text NOT NULL CHECK (btrim(contact) <> '')
);
