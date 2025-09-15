-- Add columns to store more detailed user persona information
-- Using IF NOT EXISTS makes this script safe to run multiple times (idempotent).
ALTER TABLE users ADD COLUMN IF NOT EXISTS technical_expertise_level INTEGER DEFAULT 3;
ALTER TABLE users ADD COLUMN IF NOT EXISTS industry_role VARCHAR(100);

-- Add comments to explain the new columns
COMMENT ON COLUMN users.technical_expertise_level IS 'A rating (e.g., 1-10) of the user''s technical knowledge.';
COMMENT ON COLUMN users.industry_role IS 'The user''s professional role, e.g., solar_installer, homeowner.';

