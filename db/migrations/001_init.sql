CREATE EXTENSION IF NOT EXISTS "uuid-ossp";

CREATE TABLE IF NOT EXISTS users (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  email text UNIQUE NOT NULL,
  role text NOT NULL CHECK (role IN (ADMIN,ANALYST,INVESTOR)),
  pwd_hash text NOT NULL,
  two_factor boolean DEFAULT false,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE IF NOT EXISTS recommendations (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  author_id uuid NOT NULL REFERENCES users(id),
  symbol text NOT NULL,
  side text NOT NULL CHECK (side IN (BUY,SELL)),
  entry numeric NOT NULL,
  tp numeric NOT NULL,
  sl numeric NOT NULL,
  note text,
  status text NOT NULL DEFAULT PUBLISHED,
  published_at timestamptz DEFAULT now()
);

CREATE TABLE IF NOT EXISTS orders (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  recommendation_id uuid NOT NULL REFERENCES recommendations(id),
  user_id uuid NOT NULL REFERENCES users(id),
  exchange text NOT NULL,
  type text NOT NULL,
  side text NOT NULL,
  qty numeric NOT NULL,
  price numeric,
  status text NOT NULL DEFAULT NEW,
  created_at timestamptz DEFAULT now()
);

CREATE TABLE IF NOT EXISTS trades (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  order_id uuid NOT NULL REFERENCES orders(id),
  fill_qty numeric NOT NULL,
  fill_price numeric NOT NULL,
  filled_at timestamptz DEFAULT now()
);

CREATE TABLE IF NOT EXISTS audit_log (
  id uuid PRIMARY KEY DEFAULT uuid_generate_v4(),
  actor uuid,
  action text NOT NULL,
  payload jsonb,
  at timestamptz DEFAULT now()
);
