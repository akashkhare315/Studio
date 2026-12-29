CREATE TABLE users (id TEXT PRIMARY KEY, credits INT NOT NULL CHECK (credits>=0), reserved INT NOT NULL DEFAULT 0);
CREATE TABLE jobs (id UUID PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users, idem_key TEXT NOT NULL,
  status TEXT NOT NULL DEFAULT 'queued', created_at TIMESTAMPTZ NOT NULL DEFAULT now(),
  UNIQUE (user_id, idem_key));
INSERT INTO users (id, credits) VALUES ('alice',100), ('bob',100); -- fictional users
