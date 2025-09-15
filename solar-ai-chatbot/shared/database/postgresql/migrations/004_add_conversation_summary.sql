-- Add a column to the conversations table to store an AI-generated summary.
ALTER TABLE conversations ADD COLUMN IF NOT EXISTS conversation_summary TEXT;

COMMENT ON COLUMN conversations.conversation_summary IS 'An AI-generated summary of the conversation for quick review.';
