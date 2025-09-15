-- For the purpose of loading sample data without passwords,
-- we can temporarily make the hashed_password column nullable.
-- In a real application, this would be NOT NULL and handled by the user registration service.
ALTER TABLE users ALTER COLUMN hashed_password DROP NOT NULL;

COMMENT ON COLUMN users.hashed_password IS 'Hashed user password. Can be NULL for system-generated or sample users.';
