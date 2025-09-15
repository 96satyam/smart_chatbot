-- Step 11: Performance Optimization
-- This script adds indexes to frequently queried columns to speed up data retrieval.

-- Create an index on the user_id column in the conversations table.
-- This will make lookups for all conversations belonging to a specific user much faster.
CREATE INDEX IF NOT EXISTS idx_conversations_user_id ON conversations(user_id);

-- Create an index on the conversation_id column in the messages table.
-- This is a crucial index, as we will constantly be fetching all messages for a given conversation.
CREATE INDEX IF NOT EXISTS idx_messages_conversation_id ON messages(conversation_id);

-- Create an index on the timestamp column in the messages table.
-- This will speed up sorting messages by time, which is a very common operation.
CREATE INDEX IF NOT EXISTS idx_messages_timestamp ON messages(timestamp);

-- The user_profiles table from the prompt was not in our initial schema.
-- If we were to add it, this would be the correct way to index it:
-- CREATE UNIQUE INDEX IF NOT EXISTS idx_user_profiles_user_id ON user_profiles(user_id);