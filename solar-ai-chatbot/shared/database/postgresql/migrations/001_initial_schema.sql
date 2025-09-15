-- Migration: 001_initial_schema.sql
-- Description: Sets up the initial tables for the solar chatbot application,
-- including users, conversations, messages, agents, and knowledge articles.
-- It also establishes critical row-level security for user data isolation.

-- First, enable the pgcrypto extension to generate UUIDs
CREATE EXTENSION IF NOT EXISTS "pgcrypto";

-- Table: users
-- Purpose: Stores core information about each user.
CREATE TABLE users (
    user_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    email VARCHAR(255) UNIQUE NOT NULL,
    hashed_password TEXT NOT NULL, -- Storing hashed passwords, not plain text
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    user_tier VARCHAR(50) DEFAULT 'basic' NOT NULL,
    preferences JSONB DEFAULT '{}'::jsonb,
    technical_expertise_level INTEGER DEFAULT 3 CHECK (technical_expertise_level BETWEEN 1 AND 10),
    is_active BOOLEAN DEFAULT true NOT NULL
);

COMMENT ON TABLE users IS 'Stores user account and profile information.';
COMMENT ON COLUMN users.user_id IS 'Unique identifier for the user.';
COMMENT ON COLUMN users.preferences IS 'Stores user-specific settings as a JSON object.';


-- Table: agents
-- Purpose: Stores information about the different solar AI agents.
CREATE TABLE agents (
    agent_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    name VARCHAR(100) NOT NULL,
    description TEXT,
    capabilities TEXT[], -- An array of strings describing what the agent can do
    version VARCHAR(20),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    is_active BOOLEAN DEFAULT true NOT NULL
);

COMMENT ON TABLE agents IS 'Stores details about the available AI agents in the system.';


-- Table: conversations
-- Purpose: Stores metadata for each conversation session.
CREATE TABLE conversations (
    conversation_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    user_id UUID NOT NULL REFERENCES users(user_id) ON DELETE CASCADE,
    agent_id UUID REFERENCES agents(agent_id), -- Can be null if it's a general chat
    start_time TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    end_time TIMESTAMP WITH TIME ZONE,
    summary TEXT,
    user_satisfaction_rating INTEGER CHECK (user_satisfaction_rating BETWEEN 1 AND 5)
);

COMMENT ON TABLE conversations IS 'Represents a single conversation session between a user and an agent.';


-- Table: messages
-- Purpose: Stores every single message within a conversation.
CREATE TABLE messages (
    message_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    conversation_id UUID NOT NULL REFERENCES conversations(conversation_id) ON DELETE CASCADE,
    sender_type VARCHAR(10) NOT NULL CHECK (sender_type IN ('user', 'bot')),
    content TEXT NOT NULL,
    timestamp TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    metadata JSONB DEFAULT '{}'::jsonb -- For storing emotion analysis, intent, etc.
);

COMMENT ON TABLE messages IS 'Stores individual messages exchanged within a conversation.';
COMMENT ON COLUMN messages.metadata IS 'Stores rich metadata like sentiment, intent, entities, etc.';


-- Table: knowledge_articles
-- Purpose: Stores the documents and data for our knowledge base.
CREATE TABLE knowledge_articles (
    article_id UUID PRIMARY KEY DEFAULT gen_random_uuid(),
    title VARCHAR(255) NOT NULL,
    content TEXT NOT NULL,
    source_url VARCHAR(512),
    author VARCHAR(100),
    created_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP WITH TIME ZONE DEFAULT CURRENT_TIMESTAMP,
    embedding_vector_id VARCHAR(255) -- The ID of the corresponding vector in Pinecone
);

COMMENT ON TABLE knowledge_articles IS 'Stores articles and documents for the knowledge base.';
COMMENT ON COLUMN knowledge_articles.embedding_vector_id IS 'Reference to the vector in the vector database (e.g., Pinecone).';


--- CRITICAL: ROW-LEVEL SECURITY (RLS) FOR USER DATA ISOLATION ---

-- We will apply security policies to tables containing sensitive user data.
-- This is a database-level firewall that prevents one user from ever seeing another's data.

-- Enable RLS on the conversations table
ALTER TABLE conversations ENABLE ROW LEVEL SECURITY;

-- Create a policy that allows a user to only access their own conversations.
-- NOTE: We will need a way to set the 'request.user.id' for this to work.
-- This will be handled by our application's middleware later.
CREATE POLICY user_can_only_access_own_conversations
ON conversations
FOR ALL
USING (user_id = (current_setting('request.user.id', true)::UUID));


-- Enable RLS on the messages table
-- We check ownership through the conversation_id
ALTER TABLE messages ENABLE ROW LEVEL SECURITY;

CREATE POLICY user_can_only_access_own_messages
ON messages
FOR ALL
USING (
    conversation_id IN (
        SELECT conversation_id FROM conversations WHERE user_id = (current_setting('request.user.id', true)::UUID)
    )
);

-- We don't apply RLS to `users` in this way yet, as a user needs to be able to
-- query their own row. More specific policies for 'SELECT' vs 'UPDATE'
-- will be added later as needed.
