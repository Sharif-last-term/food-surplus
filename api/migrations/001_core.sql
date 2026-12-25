CREATE TABLE accounts (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    display_name text NOT NULL CHECK (btrim(display_name) <> ''),
    role text NOT NULL CHECK (role IN ('donor', 'institution', 'reviewer', 'coordinator', 'admin', 'driver'))
);

CREATE TABLE offers (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    donor_id bigint NOT NULL REFERENCES accounts,
    food_type text NOT NULL CHECK (btrim(food_type) <> ''),
    portions integer NOT NULL CHECK (portions > 0),
    prepared_at timestamptz NOT NULL,
    pickup_deadline timestamptz NOT NULL CHECK (pickup_deadline > prepared_at),
    storage text NOT NULL CHECK (btrim(storage) <> ''),
    location text NOT NULL CHECK (btrim(location) <> '')
);

CREATE TABLE requests (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    institution_id bigint NOT NULL REFERENCES accounts,
    food_type text NOT NULL CHECK (btrim(food_type) <> ''),
    portions integer NOT NULL CHECK (portions > 0),
    receive_from timestamptz NOT NULL,
    receive_until timestamptz NOT NULL CHECK (receive_until > receive_from)
);

-- A missing decision means the offer is pending.
CREATE TABLE reviews (
    offer_id bigint PRIMARY KEY REFERENCES offers,
    reviewer_id bigint NOT NULL REFERENCES accounts,
    decision text NOT NULL CHECK (decision IN ('approved', 'rejected')),
    reason text,
    decided_at timestamptz NOT NULL DEFAULT now(),
    CHECK (decision <> 'rejected' OR btrim(coalesce(reason, '')) <> '')
);

CREATE TABLE allocations (
    id bigint GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
    offer_id bigint NOT NULL REFERENCES offers,
    request_id bigint NOT NULL REFERENCES requests,
    coordinator_id bigint NOT NULL REFERENCES accounts,
    portions integer NOT NULL CHECK (portions > 0),
    allocated_at timestamptz NOT NULL DEFAULT now()
);
