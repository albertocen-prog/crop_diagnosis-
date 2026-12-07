CREATE TABLE IF NOT EXISTS organizations (
    id UUID PRIMARY KEY,
    name TEXT NOT NOT NULL,
    active BOOLEAN NOT NULL DEFAULT TRUE,
    total_seats INTEGER NOT NULL DEFAULT 0
);

CREATE TABLE IF NOT EXISTS organization_members (
    id UUID PRIMARY KEY,
    organization_id UUID NOT NULL REFERENCES organizations(id),
    user_id UUID NOT NULL,
    role TEXT NOT NULL,
    seat_assigned BOOLEAN NOT NULL DEFAULT FALSE,
    UNIQUE (organization_id, user_id)
);
